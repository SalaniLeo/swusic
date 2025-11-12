class musicClass {
    songs: Record<string, unknown> = $state({} as Record<string, unknown>);
    currentlyPlayingSong = $state();
	playlists: Record<string, unknown> = $state({} as Record<string, unknown>);
	currentlyPaused = $state(false);
	musicVolume = $state(0.5)
	currentlyPlayingSource: HTMLAudioElement | undefined = $state()
	currentSongPercentage = $derived(this.currentlyPlayingSource?.currentTime)

	songTimeout : number | undefined = $state();

	backendUrl = $state();

	constructor(data: {}) {
		this.songs = data;
    }

    init(playlists: any, backendUrl: String) {
		this.playlists = playlists;
		this.backendUrl = backendUrl
    }

	setCurrentlyPlayingSource(songName: any) {
		if(songName === this.currentlyPlayingSong) {
			if(this.currentlyPaused) {
				this.setCurrentlyPaused(false)
			}
			return
		}
		if(this.currentlyPlayingSource !== undefined) {
			this.setCurrentlyPaused(true)
		}
		this.currentlyPlayingSource = new Audio(`${this.backendUrl}/media/song/${songName.name}`);
		this.setCurrentlyPaused(false)
		
	}

	getCurrentlyPlayingSource = () => {
		return this.currentlyPlayingSource
	}


	setMusicVolume(value: number) {
		this.musicVolume = value
		if (this.currentlyPlayingSource) {
			this.currentlyPlayingSource.volume = value
		}
	}

	getMusicVolume = () => {
		return this.musicVolume
	}

    getCurrentSongPercentage = () => {
		return this.currentSongPercentage
	}

	setCurrentlyPaused(currentlyPaused: any) {
		this.currentlyPaused = currentlyPaused;
		if(this.currentlyPaused) {
			this.currentlyPlayingSource?.pause()
		} else {
			this.currentlyPlayingSource?.play()
			this.updatePercentage()
		}
	}

	updatePercentage() {
		this.songTimeout = setTimeout(() => {
			if (
				this.currentlyPlayingSource &&
				typeof this.currentlyPlayingSource.currentTime === 'number' &&
				typeof this.currentlyPlayingSource.duration === 'number' &&
				this.currentlyPlayingSource.duration > 0
			) {
				this.currentSongPercentage = (this.currentlyPlayingSource.currentTime / this.currentlyPlayingSource.duration) * 100;
			} else {
				this.currentSongPercentage = 0;
			}
			this.updatePercentage()
		}, 1000)
	}

	setSongPercentage(percentage : number) {
  		this.currentSongPercentage = percentage
	}

    getCurrentlyPaused = () => {
		return this.currentlyPaused;
	}

	setCurrentlyPlayingSong(currentlyPlayingSong: any) {
		this.setCurrentlyPlayingSource(currentlyPlayingSong)
		this.currentlyPlayingSong = currentlyPlayingSong;
	}
    
    getCurrentlyPlayingSong = () => {
		return this.currentlyPlayingSong;
	}

    setPlaylists(playlists: {}) {
		this.playlists = playlists;
	}

	getPlaylist = (id: String) => {
		return Object.values(this.playlists).find(item => {
			const typedItem = item as { id?: string | number };
			return String(typedItem.id) === String(id);
		});
	}
    
	delPlaylist = (id: String) => {
		if (Array.isArray(this.playlists)) {
			const arr = this.playlists as unknown as any[];
			const index = arr.findIndex(item => String(item?.id) === String(id));
			if (index === -1) return false;
			const newArr = arr.slice(0, index).concat(arr.slice(index + 1));
			this.playlists = newArr as unknown as Record<string, unknown>;
			return true;
		}

		const entries = Object.entries(this.playlists) as [string, any][];
		const found = entries.find(([, item]) => String(item?.id) === String(id));
		if (!found) return false;
		const keyToDelete = found[0];
		const newPlaylists: Record<string, unknown> = {};
		for (const [k, v] of entries) {
			if (k === keyToDelete) continue;
			(newPlaylists as any)[k] = v;
		}
		this.playlists = newPlaylists;
		return true;
	}

    getPlaylists = () => {
		return this.playlists;
	}

    setSongs(songs:  {}) {
		this.songs = songs;
	}
    
    getSongs = () => {
		return this.songs;
	}

	

}

export const music = new musicClass({});