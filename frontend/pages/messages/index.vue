<template>
  <div class="flex max-w-lg mx-auto my-4 max-h-screen h-screen">
    <!-- Contacts -->
    <div class="flex flex-col gap-2 rounded-l w-16 bg-stone-100 items-center">
      <div class="my-2">
      <img v-for="(image, idx) in images" :key="idx" :src="image" class="w-12 h-12 rounded-full mb-2 hover:brightness-90 transition duration-200 cursor-pointer" />
      </div>
    </div>
    <!-- Messages -->
    <div class="flex-1 rounded-r max-w-lg mx-auto bg-stone-50 flex flex-col h-full px-2">
      <div class="flex-1 overflow-y-auto py-4 flex flex-col gap-2">
        <div
          v-for="(msg, idx) in messages"
          :key="idx"
          class="flex"
          :class="msg.sender === 'me' ? 'justify-end' : 'justify-start'"
        >
          <div
            :class="[
              'rounded-lg px-4 py-2 text-sm max-w-[75%]',
              msg.sender === 'me' ? 'bg-blue-200 text-right' : 'bg-stone-200 text-left'
            ]"
          >
            {{ msg.text }}
          </div>
        </div>
      </div>
      <form class="flex items-center p-2" @submit.prevent="sendMessage">
        <input
          v-model="newMessage"
          type="text"
          placeholder="Type a message..."
          class="flex-1 rounded-l px-3 py-2"
        />
        <button type="submit" class="rounded-r bg-stone-200 px-4 py-2 font-bold hover:bg-stone-300 transition">Send</button>
      </form>
    </div>
  </div>
</template>

<script setup>
const images = [
  "https://randomuser.me/api/portraits/lego/6.jpg",
  "https://randomuser.me/api/portraits/lego/7.jpg",
  "https://randomuser.me/api/portraits/lego/8.jpg"
];

const messages = ref([
  {
    text: "Hey",
    sender: "me"
  },
  {
    text: "Hi",
    sender: "them"
  },
  {
    text: "Hello",
    sender: "me"
  }
]);

const newMessage = ref("");

function sendMessage() {
  if (newMessage.value.trim() !== "") {
    messages.value.push({
      text: newMessage.value,
      sender: "me"
    });
    newMessage.value = "";
  }
}
</script>