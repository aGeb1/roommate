<template>
  <div class="rounded-lg max-w-lg mx-auto my-4 bg-stone-100">
    <div class="rounded-t bg-stone-200">
      <div class="p-4 flex">
        <img class="w-24 h-24 rounded" :src="imageSrc"/>
        <div class="px-2">
          <h1 class="text-xl font-bold">Firstname Lastname</h1>
          <p>Alfa Bravo Charlie Delta Echo Foxtrot Golf Hotel India Juliett Kilo Lima Mike.</p>
        </div>
      </div>
    </div>
    <div class="px-6 py-4">
      <EditComponent v-if="contents.length" v-for="(content, idx) in contents" :isEditing="isEditing" :content="content"/>
      <div v-else class="text-center text-gray-500">
        No components added yet.
      </div>
      <div v-if="isEditing">
        <div v-if="isAddingComponent" class="flex gap-2">
          <button
            class="flex-1 text-center rounded bg-stone-200 hover:bg-stone-300 py-2"
            @click="handleAddComponent('prompt')"
          >
            Add Prompt
          </button>
          <button
            class="flex-1 text-center rounded bg-stone-200 hover:bg-stone-300 py-2"
            @click="handleAddComponent('image')"
          >
            Add Image
          </button>
          <button
            class="w-10 px-3 py-1 rounded bg-stone-200 hover:bg-stone-300"
            @click="isAddingComponent = false"
          >
            X
          </button>
        </div>
        <button v-else class="w-full text-center rounded bg-stone-200 hover:bg-stone-300 py-2" @click="isAddingComponent = true">
          Add component
        </button>
      </div>
    </div>
    <div class="px-6 pb-4 text-right">
      <button class="px-2 py-1 rounded-lg bg-stone-200 hover:bg-stone-300" @click="isEditing = !isEditing">
        {{ isEditing ? 'Save Changes' : 'Edit Profile' }}
      </button>
    </div>
  </div>
</template>

<script setup>
const imageSrc = "https://randomuser.me/api/portraits/lego/6.jpg";
const contents = ref([]);
const isEditing = ref(false);
const isAddingComponent = ref(false);

const handleAddComponent = (t) => {
  contents.value.push({
    form: t,
    q: t === 'prompt' ? 'New Prompt?' : '',
    a: t === 'prompt' ? 'Your answer here.' : '',
    src: t === 'image' ? 'https://placehold.co/600x400?text=Image+Placeholder' : ''
  });
  isAddingComponent.value = false;
};
</script>