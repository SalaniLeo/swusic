<script>
	import PopupModal from './popupModal.svelte';
	import CoverUploader from './coverUploader.svelte';

	let { showModal = $bindable(), response = $bindable() } = $props();
</script>

<PopupModal bind:showModal>
	{#snippet children()}
		<h2>Delete playlists?</h2>
	{/snippet}

	{#snippet footer()}
		<button
			onclick={() => {
				response = true;
			}}>Yes</button
		>
		<button
			onclick={() => {
				response = false;
				showModal = false;
			}}>No</button
		>
	{/snippet}
</PopupModal>
