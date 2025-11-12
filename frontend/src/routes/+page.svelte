<script lang="ts">
	import SongCard from '$lib/elements/songCard.svelte';
	import { music } from '$lib/music.svelte.js';
	import { user } from '$lib/user.svelte.js';

	let { data } = $props();

	console.log(data);

	music.setSongs(data.songs.music_files);
</script>

<!-- <img
	width="200px"
	src="{data.backend_addr}/media/song/cover/Rkomi,%20Irama,%20Shablo%20-%20LUNA%20PIENA%20(con%20IRAMA).mp3.jpg"
	alt="Cover image for Rkomi, Irama, Shablo - LUNA PIENA"
/> -->

<div class="wrapper hexpand vexpand scroll">
	<div class="home flexcolumn hstartalign vstartalign padding4 gap4">
		{#if user.getLogged()}
			<h1>Hi, {user.getUsername()}!</h1>
		{/if}
		<div class="flexcolumn gap3 hexpand">
			<div class="space-between flexrow valign">
				<h3>New additions</h3>
				<!-- <button class="transparent">A</button> -->
			</div>
			<div class="hexpand flexrow scroll gap3">
				{#each Object.values(music.getSongs()) as song}
					<SongCard {song} {data}></SongCard>
				{/each}
			</div>
		</div>
		<div class="flexcolumn gap3 hexpand">
			<div class="space-between flexrow valign">
				<h3>Available Music</h3>
				<button class="transparent">A</button>
			</div>
			<div class="hexpand flexrow-responsive scroll gap3 halign">
				{#each Object.values(music.getSongs()) as song}
					<SongCard {song} {data}></SongCard>
				{/each}
			</div>
		</div>
	</div>
</div>
