<script lang="ts">
	import { goto } from '$app/navigation';

	let { data } = $props();

	function logout() {
		document.cookie = 'session=; Max-Age=0; path=/; SameSite=Lax';
		goto('/auth/login');
	}
</script>

<div class="wrapper hexpand vexpand">
	<div class="flexcolumn vstartalign padding4 gap4">
		<div
			class="flexcolumn gap4
        "
		>
			<h1>Profile</h1>
			<div class="flexcolumn gap3">
				<p>Username: {data.user.username}</p>
				<p>Email: {data.user.email}</p>
				<p>Admin: {data.user.admin ? 'Yes' : 'No'}</p>
			</div>
		</div>
		<button
			onclick={() => {
				logout();
			}}>Log out</button
		>
	</div>
</div>

<style>
	p {
		margin: 0;
	}
</style>
