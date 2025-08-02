<template>
  <div class="rounded-lg max-w-lg mx-auto my-4 bg-stone-100">
    <div class="rounded-t bg-stone-200">
      <div class="p-4 flex">
        <img class="w-24 h-24 rounded" :src="profile.pictureSrc"/>
        <div class="px-2">
          <h1 class="text-xl font-bold">{{ profile.name }}</h1>
          <p>{{ profile.description }}</p>
        </div>
      </div>
    </div>
    <div class="px-6 py-4">
      <ViewComponent v-for="(content, idx) in profile.contents" :content="content" :first="idx === 0"/>
      <div class="flex gap-2 mt-4">
        <button class="flex-1 text-center rounded bg-stone-200 hover:bg-stone-300 py-2">
          Message
        </button>
        <button class="flex-1 text-center rounded bg-stone-200 hover:bg-stone-300 py-2">
          Next Profile
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
const profile = {
  name: "Firstname Lastname",
  description: "Alfa Bravo Charlie Delta Echo Foxtrot Golf Hotel India Juliett Kilo Lima Mike.",
  pictureSrc: "https://randomuser.me/api/portraits/lego/6.jpg",
  contents: [
    {
      form: "prompt",
      q: "How are you ?",
      a: "I am okay."
    },
    {
      form: "image",
      src: "https://placehold.co/600x400?text=Image+Placeholder"
    }
  ]
};
</script>