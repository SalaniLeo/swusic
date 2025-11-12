<script>
	import { music } from '$lib/music.svelte';
	import { createPlaylist } from '$lib/playlists';
	import CoverUploader from './coverUploader.svelte';
	import Modal from './modal.svelte';

	let {
		showModal = $bindable(),
		playlist_name = $bindable(),
		playlist_description = $bindable(),
		icon = $bindable(),
		is_edit = false
	} = $props();

	let error = $state('');

	async function create() {
		let create = await createPlaylist(playlist_name, playlist_description, icon);

		if (create.status === 200) {
			showModal = !showModal;
			playlist_name = '';
			playlist_description = '';
			// @ts-ignore
			music.setPlaylists([...music.getPlaylists(), create.playlist]);
		} else {
			error = create.message;
		}
	}
</script>

<Modal bind:showModal>
	{#snippet header()}
		<h2>{is_edit ? 'Edit Playlist' : 'Create Playlist'}</h2>
	{/snippet}

	{#snippet children()}
		<div class="flexrow-responsive gap3 valign halign">
			<div class="flexcolumn gap3 hexpand" style="max-width: 20rem;">
				<input
					type="text"
					name="name"
					id="playlist_name"
					placeholder="Title"
					bind:value={playlist_name}
				/>
				<textarea
					name="description"
					cols="40"
					rows="4"
					class="vexpand"
					placeholder="Description"
					bind:value={playlist_description}
				></textarea>
			</div>
			<CoverUploader bind:icon></CoverUploader>
		</div>
	{/snippet}

	{#snippet footer()}
		<div class="flexrow gap4 valign">
			<div class="flexrow hstartalign valign gap3" style="height: 30px;">
				<button onclick={() => create()}
					>{#if is_edit}Save Changes{:else}Create Playlist
					{/if}</button
				>
				<button onclick={() => (showModal = !showModal)}>Close</button>
			</div>
			{#if error !== ''}
				<p class="error">{error}</p>
			{/if}
		</div>
	{/snippet}
</Modal>
