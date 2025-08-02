<template>
  <div class="'w-full relative group my-3">
    <!-- Prompts -->
    <div v-if="props.content.form === 'prompt'">
      <div class="border border-black min-h-32 px-3 py-1">
        <template v-if="props.isEditing">
          <input
            v-model="editableQ"
            class="italic text-lg w-full bg-transparent border-b border-stone-300 focus:outline-none mb-2"
            placeholder="Prompt question..."
          />
          <textarea
            v-model="editableA"
            class="p-2 text-xl w-full bg-transparent border rounded focus:outline-none"
            placeholder="Prompt answer..."
            rows="2"
          />
        </template>
        <template v-else>
          <label class="italic text-lg">{{ editableQ }}</label>
          <p class="p-2 text-xl">{{ editableA }}</p>
        </template>
      </div>
    </div>
    <!-- Images -->
    <div v-if="props.content.form === 'image'">
      <img v-if="props.content.src" class="rounded-lg" :src="props.content.src">
      <div v-else class="h-40 bg-stone-200 flex items-center justify-center rounded-lg">
        <span class="text-gray-500 italic">No Image Available</span> 
      </div>
      <button
        v-if="isEditing"
        class="absolute bottom-2 right-2 bg-stone-200 hover:bg-stone-300 rounded px-3 py-1"
      >
        Edit Image
      </button>
    </div>
  </div>
</template>

<script setup>
// const editableQ = ref(props.content.q || '');
// const editableA = ref(props.content.a || '');

const props = defineProps({
  content: {
    type: Object,
    required: false
  },
  first: {
    type: Boolean,
    default: false
  },
  isEditing: {
    type: Boolean,
    default: false
  }
})

const imageSrc = "";
// const imageSrc = "https://placehold.co/600x400?text=Image+Placeholder";
</script>