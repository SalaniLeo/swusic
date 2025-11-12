export async function createPlaylist(name: string, description: string, icon: any) {
    try {
        const formData = new FormData();
        formData.append("name", name);
        formData.append("description", description);
        formData.append("icon", icon);

        const response = await fetch(`/music/playlists/create`, {
            method: "POST",
            body: formData
        });

        return await response.json();
    } catch (error: any) {
        return { success: false, error: error.message };
    }

}

export async function getPlaylists(fetch: Function) {
    try {
        const response = await fetch("/music/playlists/get");
        return await response.json();
    } catch (error: any) {
        return { success: false, error: error.message };
    }
}

export async function getPlaylist(fetch: Function, id: string) {
    try {
        const response = await fetch(`/music/playlists/${id}`);
        return await response.json();
    } catch (error: any) {
        return { success: false, error: error.message };
    }
}

export async function delPlaylist(user_id: string, playlist_id: string) {
    try {
        const response = await fetch(`/music/playlists/delete`, {
            method: "POST",
            body: JSON.stringify({
                playlist_id,
                user_id
            })
        });
        return await response.json();
    } catch (error: any) {
        return { success: false, error: error.message };
    }
}