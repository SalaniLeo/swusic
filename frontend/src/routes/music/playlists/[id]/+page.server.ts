import { music } from "$lib/music.svelte";

export function load({ params }) {
    return {
		id: params.id,
        playlist: music.getPlaylist(params.id)
    };
}
