<script lang="ts">
	import { goto } from '$app/navigation';
	import favicon from '$lib/assets/favicon.svg';
	import { music } from '$lib/music.svelte';
	import { user } from '$lib/user.svelte';
	import CreatePlaylist from './createPlaylist.svelte';

	let showModal = $state(false);

	let { data, showsidebar = $bindable() } = $props();

	function create_playlist() {
		showModal = true;
	}

	let ar = ['NAV', 'DIV'];

	function showsidebarHandler(action: any) {
		if (!ar.includes(action['target'].nodeName)) {
			showsidebar = false;
		} else if (Object.values(action['target'].classList).includes('hidesidebar')) {
			showsidebar = false;
		}
	}
</script>

<!-- svelte-ignore a11y_no_static_element_interactions -->
<!-- svelte-ignore a11y_click_events_have_key_events -->
{#if showsidebar}
	<div class="hidesidebar sidebar_overlay" onclick={showsidebarHandler}></div>
{/if}

<!-- svelte-ignore a11y_no_static_element_interactions -->
<!-- svelte-ignore a11y_click_events_have_key_events -->
<div class="hidesidebar flexrow wrapper vexpand" class:showsidebar onclick={showsidebarHandler}>
	<nav class="gap4 space-between flexcolumn vexpand">
		<div class="flexcolumn valign gap5 padding4">
			<div class="halign valign flexrow gap2">
				<img src={favicon} width="32px" alt="appicon" />
				<h1>swusic</h1>
			</div>
			<div class="content flexcolumn gap4 hexpand vexpand">
				<div class="shortcuts flexcolumn gap4 halign valign hexpand">
					<div class="flexrow gap2 vendalign hexpand">
						<a href="/" class="flexrow gap2 vendalign hexpand">
							<svg width="24px" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"
								><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g
									id="SVGRepo_tracerCarrier"
									stroke-linecap="round"
									stroke-linejoin="round"
								></g><g id="SVGRepo_iconCarrier">
									<path
										d="M2 12.2039C2 9.91549 2 8.77128 2.5192 7.82274C3.0384 6.87421 3.98695 6.28551 5.88403 5.10813L7.88403 3.86687C9.88939 2.62229 10.8921 2 12 2C13.1079 2 14.1106 2.62229 16.116 3.86687L18.116 5.10812C20.0131 6.28551 20.9616 6.87421 21.4808 7.82274C22 8.77128 22 9.91549 22 12.2039V13.725C22 17.6258 22 19.5763 20.8284 20.7881C19.6569 22 17.7712 22 14 22H10C6.22876 22 4.34315 22 3.17157 20.7881C2 19.5763 2 17.6258 2 13.725V12.2039Z"
										stroke="var(--font-primary-color)"
										stroke-width="1.5"
									></path>
									<path
										d="M15 18H9"
										stroke="var(--font-secondary-color)"
										stroke-width="1.5"
										stroke-linecap="round"
									></path>
								</g></svg
							>
							<h3>Home</h3></a
						>
					</div>
					{#if user.getLogged()}
						<div class="flexrow gap2 vendalign hexpand">
							<a class="flexrow gap2 hexpand" href="/liked">
								<svg
									width="24px"
									fill="var(--font-primary-color)"
									viewBox="0 0 24 24"
									xmlns="http://www.w3.org/2000/svg"
									><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g
										id="SVGRepo_tracerCarrier"
										stroke-linecap="round"
										stroke-linejoin="round"
									></g><g id="SVGRepo_iconCarrier"
										><path
											d="M20.5,4.609A5.811,5.811,0,0,0,16,2.5a5.75,5.75,0,0,0-4,1.455A5.75,5.75,0,0,0,8,2.5,5.811,5.811,0,0,0,3.5,4.609c-.953,1.156-1.95,3.249-1.289,6.66,1.055,5.447,8.966,9.917,9.3,10.1a1,1,0,0,0,.974,0c.336-.187,8.247-4.657,9.3-10.1C22.45,7.858,21.453,5.765,20.5,4.609Zm-.674,6.28C19.08,14.74,13.658,18.322,12,19.34c-2.336-1.41-7.142-4.95-7.821-8.451-.513-2.646.189-4.183.869-5.007A3.819,3.819,0,0,1,8,4.5a3.493,3.493,0,0,1,3.115,1.469,1.005,1.005,0,0,0,1.76.011A3.489,3.489,0,0,1,16,4.5a3.819,3.819,0,0,1,2.959,1.382C19.637,6.706,20.339,8.243,19.826,10.889Z"
										></path></g
									></svg
								>
								<h3>Liked</h3></a
							>
						</div>
					{/if}
				</div>
				<div class="flexcolumn gap3">
					{#if user.getLogged()}
						<div class="nav-separator hexpand">
							<hr />
						</div>
						<div class="hidesidebar create_playlist selectonhover padding1 radius-medium">
							<button
								class="transparent flexrow valign gap2"
								onclick={() => {
									create_playlist();
								}}
							>
								<svg width="24px" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"
									><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g
										id="SVGRepo_tracerCarrier"
										stroke-linecap="round"
										stroke-linejoin="round"
									></g><g id="SVGRepo_iconCarrier">
										<path
											d="M6 12H18M12 6V18"
											stroke="var(--font-primary-color)"
											stroke-width="2"
											stroke-linecap="round"
											stroke-linejoin="round"
										></path>
									</g></svg
								>
								<h3>Create</h3>
							</button>
						</div>
					{/if}
					{#if user.getLogged()}
						<!-- svelte-ignore a11y_no_static_element_interactions -->
						{#each Object.values(music.getPlaylists() as Record<string, any>) as playlist}
							<!-- svelte-ignore a11y_click_events_have_key_events -->
							<div
								class="hidesidebar playlist flexrow gap2 vendalign hexpand selectonhover padding1 radius-medium"
								onclick={() => goto(`/music/playlists/${playlist.id}`)}
							>
								<img
									src="{data.backend_addr}/media/playlist/cover/{playlist.cover}"
									alt=""
									width="24px"
									height="24px"
									class="border radius-medium"
								/>
								<div class="playlist border-bottom">
									<p>{playlist.name}</p>
								</div>
							</div>
						{/each}
					{/if}
				</div>
			</div>
		</div>
		<div class="flexcolumn gap4 hexpand">
			<div class="hidesidebar user padding4 border-top valign">
				{#if user.getLogged()}
					<div class="flexrow gap3">
						<!-- svelte-ignore a11y_consider_explicit_label -->
						<button class="transparent valign" onclick={() => logout()}>
							<svg width="22" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"
								><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g
									id="SVGRepo_tracerCarrier"
									stroke-linecap="round"
									stroke-linejoin="round"
								></g><g id="SVGRepo_iconCarrier">
									<rect width="24" height="24"></rect>
									<path
										fill-rule="evenodd"
										clip-rule="evenodd"
										d="M6 8C6 4.68629 8.68629 2 12 2C15.3137 2 18 4.68629 18 8C18 11.3137 15.3137 14 12 14C8.68629 14 6 11.3137 6 8Z"
										fill="var(--font-primary-color)"
									></path>
									<path
										fill-rule="evenodd"
										clip-rule="evenodd"
										d="M5.43094 16.9025C7.05587 16.2213 9.2233 16 12 16C14.771 16 16.9351 16.2204 18.5586 16.8981C20.3012 17.6255 21.3708 18.8613 21.941 20.6587C22.1528 21.3267 21.6518 22 20.9592 22H3.03459C2.34482 22 1.84679 21.3297 2.0569 20.6654C2.62537 18.8681 3.69119 17.6318 5.43094 16.9025Z"
										fill="var(--font-primary-color)"
									></path>
								</g></svg
							>
						</button>
						<a href="/profile" class="valign"><h3>{user.getUsername()}</h3></a>
					</div>
				{:else}
					<a href="/auth/login" class="flexrow gap2 vendalign hexpand">
						<svg width="23" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg"
							><g id="SVGRepo_bgCarrier" stroke-width="0"></g><g
								id="SVGRepo_tracerCarrier"
								stroke-linecap="round"
								stroke-linejoin="round"
							></g><g id="SVGRepo_iconCarrier">
								<path
									d="M13 2C10.2386 2 8 4.23858 8 7C8 7.55228 8.44772 8 9 8C9.55228 8 10 7.55228 10 7C10 5.34315 11.3431 4 13 4H17C18.6569 4 20 5.34315 20 7V17C20 18.6569 18.6569 20 17 20H13C11.3431 20 10 18.6569 10 17C10 16.4477 9.55228 16 9 16C8.44772 16 8 16.4477 8 17C8 19.7614 10.2386 22 13 22H17C19.7614 22 22 19.7614 22 17V7C22 4.23858 19.7614 2 17 2H13Z"
									fill="var(--font-primary-color)"
								></path>
								<path
									d="M3 11C2.44772 11 2 11.4477 2 12C2 12.5523 2.44772 13 3 13H11.2821C11.1931 13.1098 11.1078 13.2163 11.0271 13.318C10.7816 13.6277 10.5738 13.8996 10.427 14.0945C10.3536 14.1921 10.2952 14.2705 10.255 14.3251L10.2084 14.3884L10.1959 14.4055L10.1915 14.4115C10.1914 14.4116 10.191 14.4122 11 15L10.1915 14.4115C9.86687 14.8583 9.96541 15.4844 10.4122 15.809C10.859 16.1336 11.4843 16.0346 11.809 15.5879L11.8118 15.584L11.822 15.57L11.8638 15.5132C11.9007 15.4632 11.9553 15.3897 12.0247 15.2975C12.1637 15.113 12.3612 14.8546 12.5942 14.5606C13.0655 13.9663 13.6623 13.2519 14.2071 12.7071L14.9142 12L14.2071 11.2929C13.6623 10.7481 13.0655 10.0337 12.5942 9.43937C12.3612 9.14542 12.1637 8.88702 12.0247 8.7025C11.9553 8.61033 11.9007 8.53682 11.8638 8.48679L11.822 8.43002L11.8118 8.41602L11.8095 8.41281C11.4848 7.96606 10.859 7.86637 10.4122 8.19098C9.96541 8.51561 9.86636 9.14098 10.191 9.58778L11 9C10.191 9.58778 10.1909 9.58773 10.191 9.58778L10.1925 9.58985L10.1959 9.59454L10.2084 9.61162L10.255 9.67492C10.2952 9.72946 10.3536 9.80795 10.427 9.90549C10.5738 10.1004 10.7816 10.3723 11.0271 10.682C11.1078 10.7837 11.1931 10.8902 11.2821 11H3Z"
									fill="var(--font-primary-color)"
								></path>
							</g></svg
						>
						<h3>Login</h3></a
					>
				{/if}
			</div>
		</div>
	</nav>
</div>

<CreatePlaylist bind:showModal></CreatePlaylist>

<style>
	nav {
		border-right: 1px solid var(--outline-color);
	}
	@media screen and (max-width: 720px) {
		.sidebar_overlay {
			position: fixed;
			background-color: rgba(0, 0, 0, 0.555);
			width: 100vw;
			height: 100vh;
			transform: translateX(0%) !important;
			transition-duration: 0.25s;
		}
		.wrapper {
			transform: translateX(-100%);
			position: absolute;
			transition-duration: 0.5s !important;
			background-color: var(--shadow-color-medium);
		}
		nav {
			width: min-content !important;
		}
		.showsidebar {
			display: unset !important;
			transform: translateX(0%);
			/* height: 100% !important; */
		}
	}
</style>
