<script lang="ts">
	import { goto, invalidateAll } from '$app/navigation';
	import { fetchLogin } from '$lib/auth.js';
	import { user } from '$lib/user.svelte';
	import { redirect } from '@sveltejs/kit';

	let username = $state('');
	let password = $state('');

	async function login() {
		let request = await fetchLogin(username, password);
		let response = await request.json();

		if (response.status == 200) {
			await invalidateAll();
			goto('/');
		}
	}
</script>

<div class="root halign valign">
	<div
		class="content flexcolumn padding3-responsive radius-light halign valign shadow-light border"
	>
		<div class="login hexpand flexcolumn gap4 halign valign padding2">
			<div class="login hexpand flexcolumn gap4 halign valign padding2">
				<div class="hexpand flexcolumn gap2 margin1">
					<h3 class="secondary">Username</h3>
					<input type="text" name="" id="" class="shadow-light" bind:value={username} />
				</div>
				<div class="hexpand flexcolumn gap2">
					<h3 class="secondary">Password</h3>
					<input type="password" name="" id="" class="shadow-light" bind:value={password} />
				</div>
			</div>

			<button
				onclick={() => {
					login();
				}}>Login</button
			>
			<div class="valign gap2">
				<p class="secondary">Don't have an account?</p>
				<a class="link secondary" href="/auth/register"> Sign up </a>
			</div>
		</div>
	</div>
</div>

<style>
	* {
		box-sizing: border-box;
	}
	.root {
		display: flex;
		justify-content: center;
		align-items: center;
		height: 100vh;
		width: 100%;
		padding: 1rem;
	}

	.content {
		background-color: var(--secondary-color);
		max-width: 28rem;
		min-width: 16rem;
		width: 80%;
		padding: 2rem;
		transition: width 0.3s ease-out;
	}
</style>
