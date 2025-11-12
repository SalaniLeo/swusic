from flask import Flask, request, jsonify, Response, send_from_directory
import os
from connect import get_db_connection
import psycopg2
from flask_bcrypt import Bcrypt
import jwt as pyjwt
from datetime import datetime, timedelta
from dotenv import load_dotenv
from functools import wraps
from pathlib import Path
from tinytag import TinyTag
from PIL import Image
import re
from flask import send_from_directory
import uuid
import io

def _make_json_safe(value):
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, (bytes, bytearray)):
        try:
            return value.decode('utf-8', errors='ignore')
        except Exception:
            return str(value)
    if isinstance(value, dict):
        return {str(k): _make_json_safe(v) for k, v in value.items()}

    if isinstance(value, (list, tuple, set)):
        return [_make_json_safe(v) for v in value]

    try:
        # handle objects that expose a 'pictures' or 'images' iterable
        pictures = getattr(value, 'pictures', None) or getattr(value, 'images', None)
        if pictures is not None:
            out = []
            try:
                for pic in pictures:
                    pic_info = {}
                    pic_mime = getattr(pic, 'mime', None) or getattr(pic, 'mime_type', None)
                    pic_desc = getattr(pic, 'description', None) or getattr(pic, 'desc', None)
                    pic_data = getattr(pic, 'data', None) or getattr(pic, 'binary', None)
                    if pic_mime:
                        pic_info['mime'] = str(pic_mime)
                    if pic_desc:
                        pic_info['description'] = str(pic_desc)
                    if pic_data is not None:
                        try:
                            pic_info['data_size'] = len(pic_data)
                        except Exception:
                            pic_info['data_size'] = str(type(pic_data))
                    out.append(pic_info)
                return out
            except Exception:
                return str(pictures)

        mime = getattr(value, 'mime', None)
        desc = getattr(value, 'description', None)
        data = getattr(value, 'data', None)
        if mime or desc or data is not None:
            info = {}
            if mime:
                info['mime'] = str(mime)
            if desc:
                info['description'] = str(desc)
            if data is not None:
                try:
                    info['data_size'] = len(data)
                except Exception:
                    info['data_size'] = str(type(data))
            return info
    except Exception:
        pass

    try:
        if hasattr(value, '__iter__'):
            return [_make_json_safe(v) for v in value]
    except Exception:
        pass

    try:
        return str(value)
    except Exception:
        return None

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
bcrypt = Bcrypt(app)
PLAYLIST_COVERS = "/app/covers/playlists"
SONGS_COVERS = "/app/covers/songs"
SONG_MEDIA_ROUTE = '/media/song'
COVERS_ROUTE = '/media/playlist/cover'

# Ensure cover directories exist (helps avoid FileNotFoundError when saving uploads)
for _d in (PLAYLIST_COVERS, SONGS_COVERS):
    try:
        os.makedirs(_d, exist_ok=True)
    except Exception as e:
        print(f"Warning: could not create directory {_d}: {e}")


def ensure_songs_table():
    """Create songs table if it doesn't exist."""
    try:
        cur, conn = get_db_connection()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS songs (
                id SERIAL PRIMARY KEY,
                file_path TEXT UNIQUE NOT NULL,
                title TEXT,
                artist TEXT,
                album TEXT,
                duration_seconds REAL,
                created_at TIMESTAMPTZ DEFAULT now()
            )
            """
        )
        conn.commit()
    except Exception as e:
        print(f"ensure_songs_table error: {e}")
    finally:
        try:
            cur.close()
            conn.close()
        except Exception:
            pass


# ensure songs table exists at startup
ensure_songs_table()

@app.route('/api/playlists/get/<int:playlist_id>', methods=['GET'])
def get_playlist(playlist_id):
    auth_header = request.headers.get('Authorization')
    is_valid, user_data = validate_token(auth_header)
    if not is_valid or user_data is None:
        return jsonify({
            'verified': False,
            'message': 'Invalid or expired token'
        }), 401
    username, email, user_id, admin = user_data

    cur, conn = get_db_connection()
    try:
        # cur.execute(
        #     "SELECT id, name, description, cover FROM playlists WHERE id = %s AND user_id = %s",
        #     (playlist_id, user_id)
        # )
        # playlist = cur.fetchone()
        # if not playlist:
        #     return jsonify({
        #         "message": "Playlist not found",
        #         "status": 404
        #     }), 404
        print("CIAO")
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({
            "message": "Internal server error",
            "status": 500
        }), 500
        

@app.route('/api/playlists/delete', methods=['POST'])
def del_playlist():
    auth_header = request.headers.get('Authorization')
    is_valid, user_data = validate_token(auth_header)

    if not is_valid or user_data is None:
        return jsonify({
            'verified': False,
            'message': 'Invalid or expired token'
        }), 401
    username, email, user_id, admin = user_data

    data = request.get_json()
    if not data:
        return jsonify({"response": "No data provided", "status": 400}), 400
    
    playlist_id = str(data.get('playlist_id', ''))
    user_id = str(data.get('user_id', ''))

    if not playlist_id or not user_id:
        return jsonify({
            'message': 'Missing playlist_id or user_id',
            'status': 400
        }), 400

    cur, conn = get_db_connection()
    try:
        cur.execute(
            "DELETE FROM playlists WHERE id = %s AND user_id = %s RETURNING id",
            (playlist_id, user_id)
        )
        deleted = cur.fetchone()
        conn.commit()
        if not deleted:
            return jsonify({
                'message': 'Playlist not found or not owned by user',
                'status': 404
            }), 404
        return jsonify({
            'message': 'Playlist deleted successfully',
            'status': 200
        }), 200
    except Exception as e:
        conn.rollback()
        print(f"Error: {str(e)}")
        return jsonify({
            'message': 'Internal server error',
            'status': 500
        }), 500
    finally:
        if 'cur' in locals():
            cur.close()
        if 'conn' in locals():
            conn.close()

@app.route('/api/playlists/get', methods=['GET'])
def get_playlists():
    auth_header = request.headers.get('Authorization')
    is_valid, user_data = validate_token(auth_header)

    if not is_valid or user_data is None:
        return jsonify({
            'verified': False,
            'message': 'Invalid or expired token'
        }), 401

    username, email, user_id, admin = user_data

    cur, conn = get_db_connection()
    try:
        cur.execute(
            "SELECT id, name, description, cover FROM playlists WHERE user_id = %s",
            (user_id,)
        )
        playlists = cur.fetchall()
        playlist_list = []
        for playlist in playlists:
            playlist_dict = {
                "id": playlist[0],
                "name": playlist[1],
                "description": playlist[2],
                "cover": playlist[3]
            }
            playlist_list.append(playlist_dict)

        return jsonify({
            "playlists": playlist_list,
            "status": 200
        }), 200

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({
            "message": "Internal server error",
            "status": 500
        }), 500
    finally:
        if 'cur' in locals():
            cur.close()
        if 'conn' in locals():
            conn.close()

@app.route('/api/playlists/create', methods=['POST'])
def create_playlist():
    auth_header = request.headers.get('Authorization')
    is_valid, user_data = validate_token(auth_header)

    if not is_valid or user_data is None:
        return jsonify({
            'verified': False,
            'message': 'Invalid or expired token'
        }), 401

    playlist_name = request.form.get('name', '')
    description = request.form.get('description', '')

    file = request.files.get("icon")
    if not file or file.filename == "":
        return jsonify({
            "message": "No icon selected",
            "status": 400
        }), 400

    unique_id = str(uuid.uuid4())
    _, ext = os.path.splitext(file.filename)
    cover_name = unique_id + ext
    filepath = os.path.join(PLAYLIST_COVERS, cover_name)
    # ensure directory exists before saving (defensive)
    try:
        os.makedirs(PLAYLIST_COVERS, exist_ok=True)
    except Exception:
        pass

    try:
        file.save(filepath)
    except Exception as e:
        print(f"Error saving uploaded file: {e}")
        return jsonify({
            "message": "Failed to save uploaded icon",
            "status": 500
        }), 500
    username, email, user_id, admin = user_data

    cur, conn = get_db_connection()
    try:
        # Return the entire row
        cur.execute(
            """
            INSERT INTO playlists (name, description, cover, user_id)
            VALUES (%s, %s, %s, %s)
            RETURNING *;
            """,
            (playlist_name, description, cover_name, user_id)
        )
        row = cur.fetchone()
        conn.commit()

        # Get column names so we can map row -> dict
        colnames = [desc[0] for desc in cur.description]
        playlist_dict = dict(zip(colnames, row))

        # Convert UUIDs and timestamps to strings for JSON safety
        for key, value in playlist_dict.items():
            if isinstance(value, (uuid.UUID, )):
                playlist_dict[key] = str(value)
            elif hasattr(value, "isoformat"):  # datetime, date
                playlist_dict[key] = value.isoformat()

        return jsonify({
            "message": "Playlist created successfully",
            "playlist": playlist_dict,
            "status": 200
        }), 200

    except Exception as e:
        conn.rollback()
        print(f"Error: {str(e)}")
        return jsonify({
            "message": "Internal server error",
            "status": 500
        }), 500
    finally:
        if 'cur' in locals():
            cur.close()
        if 'conn' in locals():
            conn.close()


@app.route('/media/song/<path:filename>', methods=['GET'])
def serve_music(filename):
    # print(filename)
    # auth_header = request.headers.get('Authorization')
    # is_valid, user_data = validate_token(auth_header)

    # if not is_valid or user_data is None:
    #     return jsonify({
    #         'verified': False,
    #         'message': 'Invalid or expired token'
    #     }), 401

    return send_from_directory('/app/music_data', filename)

@app.route('/media/song/cover/<path:filename>', methods=['GET'])
def serve_music_cover(filename):
    return send_from_directory('/app/covers/songs', filename)

@app.route('/media/playlist/cover/<path:filename>', methods=['GET'])
def serve_covers(filename):
    return send_from_directory('/app/covers/playlists', filename)

@app.route('/api/createdefault', methods=['GET'])
def createdefault():
    cur, conn = get_db_connection();
    try:
        cur.execute("SELECT * FROM users")
        user = cur.fetchone()

        if len(user) < 1:
            response = True
        else:
            response = False

        return jsonify({
            "response": response,
            "status": 200
        }), 200

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({
            "response": "Internal server error",
            "status": 500
        }), 500
    finally:
        if 'cur' in locals():
            cur.close()
        if 'conn' in locals():
            conn.close()

@app.route('/api/user/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"response": "No data provided", "status": 400}), 400
        
        username = str(data.get('username', ''))
        email = str(data.get('email', ''))
        password = str(data.get('password', ''))

        if not all([username, email, password]):
            return jsonify({"response": "Missing required fields", "status": 400}), 400

        password_bytes = password.encode('utf-8')
        hashed_password = bcrypt.generate_password_hash(password_bytes).decode('utf-8')
        cur, conn = get_db_connection()
        try:
            cur.execute(
                "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                (username, email, hashed_password)
            )
            conn.commit()
            return jsonify({
                "message": "Register successful",
                "status": 200
            }), 200
        except psycopg2.Error as e:
            conn.rollback()
            if e.pgcode == '23505':
                return jsonify({
                    "message": "Email already in use",
                    "status": 409
                }), 409
            raise
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({
            "message": "Internal server error",
            "status": 500
        }), 500
    finally:
        if 'cur' in locals():
            cur.close()
        if 'conn' in locals():
            conn.close()

@app.route('/api/user/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'message': 'Missing username or password'}), 400

    cur = None
    conn = None
    try:
        cur, conn = get_db_connection()
        cur.execute('SELECT id, username, email, password FROM users WHERE username = %s', 
                   (data['username'],))
        user = cur.fetchone();

        cur.execute('SELECT * FROM admins WHERE id = %s', (user[0],))
        admin = cur.fetchone();

        if user and bcrypt.check_password_hash(user[-1], data['password']):
            token = pyjwt.encode({
                'user_id': user[0],
                'username': user[1],
                'email': user[2],
                'admin': admin,
                'exp': datetime.utcnow() + timedelta(hours=24)
            }, app.config['SECRET_KEY'], algorithm='HS256');

            return jsonify({
                'message': 'Login successful',
                'token': token,
                'status': 200
            });

        return jsonify({'message': 'Invalid username or password'}), 401

    except Exception as e:
        return jsonify({'message': 'Login failed', 'error': str(e)}), 500
    
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

@app.route('/api/user/verifypassword', methods=['POST'])
def verify():
    data = request.get_json()

    if not data or not data.get('username') or not data.get('password'):
        return jsonify({'message': 'Missing username or password'}), 400

    cur = None
    conn = None
    try:
        cur, conn = get_db_connection()
        
        cur.execute('SELECT id, username, password FROM users WHERE username = %s', 
                   (data['username'],))
        user = cur.fetchone()
        
        if user and bcrypt.check_password_hash(user[2], data['password']):
            return jsonify({'message': 'Password valid', 'status': 200}), 200

        return jsonify({'message': 'Invalid password', 'status': 401}), 401

    except Exception as e:
        return jsonify({'message': 'Verify failed', 'error': str(e), 'status': 500}), 500
    
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

def validate_token(token_string):
    try:
        if not token_string or not token_string.startswith('Bearer '):
            return False, None

        token = token_string.split(' ')[1]
        
        data = pyjwt.decode(
            token,
            app.config['SECRET_KEY'],
            algorithms=['HS256']
        )
        
        cur, conn = get_db_connection()
        cur.execute(
            'SELECT username, email, id FROM users WHERE id = %s',
            (data['user_id'],)
        )
        user = cur.fetchone()
        
        if user:
            cur.execute(
                'SELECT id FROM admins WHERE id = %s',
                (data['user_id'],)
            )
            admin = cur.fetchone()
            
            user_data = list(user)
            user_data.append(admin is not None)
            
            return True, user_data

        return False, None

    except (pyjwt.ExpiredSignatureError, pyjwt.InvalidTokenError):
        return False, None
        
    finally:
        if 'cur' in locals():
            cur.close()
        if 'conn' in locals():
            conn.close()

@app.route('/api/validate', methods=['POST'])
def check_token():
    auth_header = request.headers.get('Authorization')
    is_valid, user_data = validate_token(auth_header)

    if not is_valid or user_data is None:
        return jsonify({
            'verified': False,
            'message': 'Invalid or expired token'
        }), 401

    username, email, user_id, admin = user_data

    return jsonify({
        'verified': is_valid,
        'username': username,
        'uuid': user_id,
        'email': email,
        'admin': admin
    })


def list_music_files(directory):
    """
    List all music files in the given directory (recursively), returning relative paths.
    """
    music_dir = Path(directory)
    music_extensions = {'.mp3', '.flac', '.wav', '.aac', '.ogg', '.m4a', '.wma'}
    files = []

    # Build a quick map of available cover files (stem -> filename)
    covers_dir = Path(SONGS_COVERS)
    cover_map = {}
    image_exts = {'.jpg', '.jpeg', '.png', '.webp', '.gif', '.avif'}
        
    if covers_dir.exists():
        for c in covers_dir.rglob('*'):
            if c.suffix.lower() in image_exts and c.is_file():
                cover_map[c.stem.lower()] = c.name

    for f in music_dir.rglob('*'):
        if f.suffix.lower() in music_extensions and f.is_file():
            stat = f.stat()
            # fresh dict per file
            file_info = {
                'name': str(f.relative_to(music_dir)),
                'path': str(f),
                'size': stat.st_size,
                'mtime': stat.st_mtime,
            }
            

            # extract tags and attach metadata
            # extract tags and attach metadata; TinyTag optional
            if TinyTag is not None:
                tag = TinyTag.get(str(f), image=True)

                image_data = tag.get_image()
                output_path = os.path.join('/app/covers/songs/', str(f.relative_to(music_dir)) + ".jpg")

                # Write the file
                with open(output_path, "wb") as img:
                    img.write(image_data)

                try:
                    tag_attrs = {}
                    for k, v in vars(tag).items():
                        if k.startswith('_'):
                            continue
                        tag_attrs[k] = _make_json_safe(v)
                    file_info['metadata'] = tag_attrs
                except Exception:
                    meta = {}
                    for k in dir(tag):
                        if k.startswith('_'):
                            continue
                        try:
                            val = getattr(tag, k)
                            if not callable(val):
                                meta[k] = _make_json_safe(val)
                        except Exception:
                            continue
                    file_info['metadata'] = meta

                # if still no cover, try album-based matching
                if 'cover_url' not in file_info or not file_info.get('cover_url'):
                    album = (tag.album or '').strip()
                    if album:
                        norm = re.sub(r"\W+", '', album.lower())
                        for stem, fname in cover_map.items():
                            if norm == re.sub(r"\W+", '', stem) or norm in stem:
                                file_info['cover_url'] = f"{COVERS_ROUTE}/{fname}"
                                break
            else:
                file_info['metadata'] = {}

            files.append(file_info)

    # SYNC: upsert discovered files into songs table and remove missing ones
    try:
        cur, conn = get_db_connection()
        # Upsert each discovered file
        for fi in files:
            fp = fi.get('path')
            meta = fi.get('metadata', {}) or {}
            title = meta.get('title') or meta.get('song') or None
            artist = meta.get('artist') or None
            album = meta.get('album') or None
            duration = None
            try:
                duration = float(meta.get('duration')) if meta.get('duration') is not None else None
            except Exception:
                duration = None

            try:
                cur.execute(
                    """
                    INSERT INTO songs (file_path, title, artist, album, duration_seconds)
                    VALUES (%s, %s, %s, %s, %s)
                    ON CONFLICT (file_path) DO UPDATE SET
                        title = EXCLUDED.title,
                        artist = EXCLUDED.artist,
                        album = EXCLUDED.album,
                        duration_seconds = EXCLUDED.duration_seconds
                    RETURNING id;
                    """,
                    (fp, title, artist, album, duration)
                )
            except Exception as e:
                # Log and continue; don't let DB errors break listing
                print(f"songs upsert error for {fp}: {e}")

        # Delete DB rows for files that no longer exist
        cur.execute("SELECT file_path FROM songs")
        db_paths = [r[0] for r in cur.fetchall()]
        missing = [p for p in db_paths if not Path(p).exists()]
        for p in missing:
            try:
                cur.execute("DELETE FROM songs WHERE file_path = %s", (p,))
            except Exception as e:
                print(f"songs delete error for {p}: {e}")

        conn.commit()
    except Exception as e:
        print(f"songs sync error: {e}")
    finally:
        try:
            cur.close()
            conn.close()
        except Exception:
            pass

    return files


@app.route('/api/music', methods=['GET'])
def get_music():
    music_files = list_music_files("/app/music_data")
    return jsonify({"music_files": music_files})



def verify_token(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None

        auth_header = request.headers.get('Authorization')
        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header.split(' ')[1]
            
        if not token:
            return jsonify({
                'message': 'Token is missing',
                'status': 401
            }), 401
            
        try:
            data = pyjwt.decode(
                token, 
                app.config['SECRET_KEY'],
                algorithms=['HS256']
            )

            cur, conn = get_db_connection()
            cur.execute(
                'SELECT id, email, username FROM users WHERE id = %s',
                (data['user_id'],)
            )
            current_user = cur.fetchone()

            if not current_user:
                raise pyjwt.InvalidTokenError()

        except pyjwt.ExpiredSignatureError:
            return jsonify({
                'message': 'Token expired',
                'status': 401
            }), 401

        except pyjwt.InvalidTokenError:
            return jsonify({
                'message': 'Invalid token',
                'status': 401
            }), 401

        finally:
            if 'cur' in locals():
                cur.close()
            if 'conn' in locals():
                conn.close()
                
        return f(current_user, *args, **kwargs)
    return decorated

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')