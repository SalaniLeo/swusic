<script lang="ts">
	let { genre } = $props();
</script>

<div class="song flexcolumn border gap2 radius-medium padding2">
	<div class="cover">
		<!-- <img width="100%" class="border" src="http://{data.backend_addr}/media/song/{song.name}.jpg" alt="" /> -->
	</div>
	<div class="flexcolumn gap2 vstartalign hstartalign">
		<p>{genre.title}</p>
	</div>
</div>
