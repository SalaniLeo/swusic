<script lang="ts">
	let { songId } = $props();
</script>

<div class="wrapper border radius-medium">
	<div class="flexcolumn">
		<p class="padding2">Add to liked</p>
		<p class="padding2">Add to playlist</p>
	</div>
</div>

<style>
	p:hover {
		background-color: var(--terthiary-color);
	}
	.wrapper {
		padding: 0 !important;
		position: absolute;
		background-color: var(--primary-color);
		transform: translateX(65%);
	}
</style>
