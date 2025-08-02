<template>
  <div class="'w-full relative group" :class="[!props.first ? 'mt-3' : '']">
    <!-- Prompts -->
    <div class="border border-black min-h-32 px-3 py-1" v-if="props.content.form === 'prompt'">
      <label class="italic text-lg">{{ props.content.q }}</label>
      <p class="p-2 text-xl">{{ props.content.a }}</p>
    </div>
    <!-- Images -->
    <div v-else>
      <img class="rounded-lg" src="https://placehold.co/600x400?text=Image+Placeholder">
    </div>
    <!-- React -->
    <div class="absolute bottom-2 right-2 p-1 rounded bg-stone-200 opacity-0 group-hover:opacity-100 transition-opacity duration-200">
      <button class="hover:bg-stone-300 rounded px-2 py-1">💬</button>
      <button class="hover:bg-stone-300 rounded px-2 py-1">❤️</button>
    </div>
  </div>
</template>

<script setup>
const props = defineProps({
  content: {
    type: Object,
    required: true
  },
  first: {
    type: Boolean,
    default: false
  }
})
</script>