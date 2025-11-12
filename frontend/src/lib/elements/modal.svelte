<script>
	let { showModal = $bindable(), header, children, footer } = $props();

	let dialog = $state(); // HTMLDialogElement

	$effect(() => {
		if (showModal) dialog.showModal();
		else dialog.close();
	});
</script>

<!-- svelte-ignore a11y_click_events_have_key_events, a11y_no_noninteractive_element_interactions -->
<dialog
	bind:this={dialog}
	onclose={() => (showModal = false)}
	onclick={(e) => {
		if (e.target === dialog) dialog.close();
	}}
>
	<div class="flexcolumn gap2 hexpand">
		{@render header?.()}
		<hr class="hexpand" />
		{@render children?.()}
		<hr class="hexpand" />
		{@render footer?.()}
	</div>
</dialog>

<style>
	dialog {
		/* width: auto !important; */
		/* margin-left: 6rem; */
		/* margin-right: 6rem; */
		/* width: 48rem; */
		border-radius: var(--border-radius-medium);
		border: 1px solid var(--border-color);
		padding: 1.5rem;
	}
	dialog::backdrop {
		background: var(--top-color);
	}
	dialog hr {
		color: var(--outline-color);
	}
	dialog[open] {
		animation: zoom 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
	}
	@keyframes zoom {
		from {
			transform: scale(0.95);
		}
		to {
			transform: scale(1);
		}
	}
	dialog[open]::backdrop {
		animation: fade 0.2s ease-out;
	}
	@keyframes fade {
		from {
			opacity: 0;
		}
		to {
			opacity: 1;
		}
	}
</style>
