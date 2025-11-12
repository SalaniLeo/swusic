<script lang="ts">
	import SongPopup from './songPopup.svelte';
	import { music } from '$lib/music.svelte';

	let { song, data } = $props();

	let openpopup = $state();

	function playSong(song: any) {
		music.setCurrentlyPlayingSong(song);
		music.setMusicVolume(0.03);
	}
</script>

<div class="song flexcolumn border space-between radius-medium padding2 gap2">
	<div class="flexcolumn gap2">
		<div class="cover">
			<img
				class="hexpand border"
				src="{data.backend_addr}/media/song/cover/{song.name}.jpg"
				alt=""
			/>
		</div>
		<div class="flexcolumn gap2 vstartalign hstartalign">
			<p>{song.metadata.title}</p>
			<small class="secondary">
				{song.metadata.artist.slice(0, 15)}
				{#if String(song.metadata.artist).length > 15}
					...
				{/if}
			</small>
		</div>
	</div>
	<!-- svelte-ignore a11y_consider_explicit_label -->
	<!-- svelte-ignore a11y_click_events_have_key_events -->
	<!-- svelte-ignore a11y_no_static_element_interactions -->
	<div class="flexrow gap2">
		<button
			class="playButton hexpand valign halign"
			onclick={() => {
				playSong(song);
			}}
		>
			<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"
				><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g
					id="SVGRepo_tracerCarrier"
					stroke-linecap="round"
					stroke-linejoin="round"
				></g><g id="SVGRepo_iconCarrier">
					<path
						fill-rule="evenodd"
						clip-rule="evenodd"
						d="M12 22C17.5228 22 22 17.5228 22 12C22 6.47715 17.5228 2 12 2C6.47715 2 2 6.47715 2 12C2 17.5228 6.47715 22 12 22ZM10.6935 15.8458L15.4137 13.059C16.1954 12.5974 16.1954 11.4026 15.4137 10.941L10.6935 8.15419C9.93371 7.70561 9 8.28947 9 9.21316V14.7868C9 15.7105 9.93371 16.2944 10.6935 15.8458Z"
						fill="var(--font-ok-color)"
					></path>
				</g></svg
			></button
		>
		<button
			class="valign halign"
			onmouseenter={() => {
				openpopup = true;
			}}
			onmouseleave={() => {
				openpopup = false;
			}}
		>
			<svg
				version="1.1"
				id="_x32_"
				xmlns="http://www.w3.org/2000/svg"
				xmlns:xlink="http://www.w3.org/1999/xlink"
				viewBox="0 0 512 512"
				xml:space="preserve"
				fill="#00000000"
				><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g
					id="SVGRepo_tracerCarrier"
					stroke-linecap="round"
					stroke-linejoin="round"
				></g><g id="SVGRepo_iconCarrier">
					<style type="text/css">
						.st0 {
							fill: var(--font-primary-color);
						}
					</style>
					<g>
						<path
							class="st0"
							d="M256,0C114.617,0,0,114.618,0,256c0,141.383,114.617,256,256,256c141.382,0,256-114.617,256-256 C512,114.618,397.382,0,256,0z M373.649,366.297H138.351V322.18h235.298V366.297z M373.649,278.055H138.351v-44.102h235.298 V278.055z M373.649,189.828H138.351v-44.117h235.298V189.828z"
						></path>
					</g>
				</g></svg
			>
			{#if openpopup}
				<SongPopup songId={song}></SongPopup>
			{/if}
		</button>
	</div>
</div>

<style>
	button {
		padding: 6px !important;
		/* background-color: var(--font-ok-color); */
	}
	svg {
		width: 24px;
	}
	.song small {
		text-wrap: wrap;
	}
	.song {
		/* max-height: 250px; */
		background-color: var(--secondary-color);
		min-width: 150px !important;
		max-width: 250px;
		width: 12%;
	}
</style>
