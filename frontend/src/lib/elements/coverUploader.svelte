<script lang="ts">
	let input: any;
	let container;
	let image: any = $state();
	let placeholder = $state();
	let showImage = $state(false);

	let { icon = $bindable() } = $props();

	function onChange() {
		const file = input.files[0];

		if (file) {
			showImage = true;

			const reader = new FileReader();
			reader.addEventListener('load', function () {
				image.setAttribute('src', reader.result);
			});

			icon = file;
			reader.readAsDataURL(file);

			return;
		}

		showImage = false;
	}
</script>

<div class="wrapper">
	<input class="input" bind:this={input} onchange={onChange} type="file" />

	<div bind:this={container} class="picker">
		{#if showImage}
			<img bind:this={image} src="" alt="Preview" />
		{:else}
			<span bind:this={placeholder}>Select cover</span>
		{/if}
	</div>
</div>

<style>
	img {
		width: 100%;
		height: auto;
	}
	.wrapper {
		min-width: 150px !important;
		max-width: 150px !important;
		height: 150px !important;
		display: grid;
	}
	.input[type='file'] {
		opacity: 0;
		grid-column: 1;
		grid-row: 1;
		width: 100%;
		height: 100%;
	}
	.picker {
		grid-column: 1;
		grid-row: 1;
		border: 1px solid var(--outline-color);
		border-radius: 0.5rem;
		overflow: hidden;
		display: flex;
		align-items: center;
		justify-content: center;
	}
	img {
		width: 100%;
	}
</style>
