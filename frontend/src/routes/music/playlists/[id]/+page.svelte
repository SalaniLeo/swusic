<script lang="ts">
	import { goto } from '$app/navigation';
	import CreatePlaylist from '$lib/elements/createPlaylist.svelte';
	import Popup from '$lib/elements/popup.svelte';
	import { music } from '$lib/music.svelte';
	import { delPlaylist } from '$lib/playlists';
	import { user } from '$lib/user.svelte';

	let { data } = $props() as { data: PageData };

	let edit = $state(false);
	let ask_delete = $state(false);
	let response = $state(false);

	type Playlist = {
		name: string;
		description: string;
		cover: string;
	};

	interface PageData {
		backendUrl: any;
		id: string;
		playlist: Playlist;
	}

	$effect(() => {
		if (response) {
			deletePlaylistHandler();
		}
	});

	async function deletePlaylistHandler() {
		let response = await delPlaylist(user.uuid, data.id);
		if (response.status != 200) {
			// TODO
		} else {
			response = false;
			ask_delete = false;
			music.delPlaylist(data.id);
			goto('/');
		}
	}
</script>

<div class="wrapper hexpand vexpand">
	<div class="flexcolumn padding3 gap3">
		<div class="flexrow space-between gap3">
			<div class="head flexrow-responsive gap4 hstartalign vstartalign">
				<div>
					<img
						src="{data.backend_addr}/media/playlist/cover/{data.playlist.cover}"
						alt="Playlist Cover"
						class="playlist-cover border radius-heavy"
					/>
				</div>
				<div class="hstartalign vstartalign playlist-info flexcolumn gap3">
					<h1 class="title">{data.playlist['name']}</h1>
					<h4 class="description">{data.playlist['description']}</h4>
				</div>
			</div>
			<!-- svelte-ignore a11y_no_static_element_interactions -->
			<!-- svelte-ignore a11y_click_events_have_key_events -->
			<div class="actions flexcolumn gap2">
				<div
					class="edit selectonhover radius-light padding2"
					onclick={() => {
						edit = !edit;
					}}
				>
					<svg width="24" viewBox="0 0 20 20" xmlns="http://www.w3.org/2000/svg" fill="none"
						><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g
							id="SVGRepo_tracerCarrier"
							stroke-linecap="round"
							stroke-linejoin="round"
						></g><g id="SVGRepo_iconCarrier">
							<path
								stroke="var(--font-primary-color)"
								stroke-linecap="round"
								stroke-linejoin="round"
								stroke-width="2"
								d="M3.8 12.963L2 18l4.8-.63L18.11 6.58a2.612 2.612 0 00-3.601-3.785L3.8 12.963z"
							></path>
						</g></svg
					>
				</div>
				<div
					class="delete selectonhover radius-light padding2"
					onclick={() => {
						ask_delete = !ask_delete;
					}}
				>
					<svg width="27" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"
						><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g
							id="SVGRepo_tracerCarrier"
							stroke-linecap="round"
							stroke-linejoin="round"
						></g><g id="SVGRepo_iconCarrier">
							<path
								d="M4 6H20M16 6L15.7294 5.18807C15.4671 4.40125 15.3359 4.00784 15.0927 3.71698C14.8779 3.46013 14.6021 3.26132 14.2905 3.13878C13.9376 3 13.523 3 12.6936 3H11.3064C10.477 3 10.0624 3 9.70951 3.13878C9.39792 3.26132 9.12208 3.46013 8.90729 3.71698C8.66405 4.00784 8.53292 4.40125 8.27064 5.18807L8 6M18 6V16.2C18 17.8802 18 18.7202 17.673 19.362C17.3854 19.9265 16.9265 20.3854 16.362 20.673C15.7202 21 14.8802 21 13.2 21H10.8C9.11984 21 8.27976 21 7.63803 20.673C7.07354 20.3854 6.6146 19.9265 6.32698 19.362C6 18.7202 6 17.8802 6 16.2V6M14 10V17M10 10V17"
								stroke="var(--font-error-color)"
								stroke-width="2"
								stroke-linecap="round"
								stroke-linejoin="round"
							></path>
						</g></svg
					>
				</div>
			</div>
		</div>
		<div class="border-top"></div>
		<div class="songs flexcolumn gap2 hstartalign vstartalign"></div>
	</div>
</div>

<CreatePlaylist
	bind:showModal={edit}
	bind:playlist_name={data.playlist['name']}
	bind:playlist_description={data.playlist['description']}
	bind:icon={data.playlist.cover}
	is_edit={true}
></CreatePlaylist>

<Popup bind:showModal={ask_delete} bind:response></Popup>

<style>
	.playlist-cover {
		width: 100%;
		/* height: 100%; */
		max-height: 26rem;
		aspect-ratio: 1 / 1;
		object-fit: cover;
	}
	h1 {
		font-size: 10rem;
	}
	h4 {
		font-size: 2rem;
		color: var(--font-secondary-color);
	}
	@media screen and (max-width: 1024px) {
		.playlist-info {
			justify-content: center !important;
		}
		.playlist-cover {
			/* width: 100%; */
			aspect-ratio: 1 / 1;
			/* height: ; */
			object-fit: cover;
		}
	}
</style>
