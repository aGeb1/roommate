<template>
  <div class="flex min-h-screen">
    <aside class="w-16 bg-stone-200 flex flex-col items-center py-6 gap-2 justify-between">
      <div class="flex flex-col items-center gap-2">
        <NuxtLink to="/" class="text-2xl rounded hover:bg-stone-300 p-2">🏠</NuxtLink>
        <NuxtLink to="/messages" class="text-2xl rounded hover:bg-stone-300 p-2">💬</NuxtLink>
      </div>
      <NuxtLink to="/profile" class="mb-2 group">
        <img src="https://randomuser.me/api/portraits/lego/6.jpg" alt="Profile" class="rounded-full h-12 w-12 transition duration-200 group-hover:brightness-90" />
      </NuxtLink>
    </aside>
    <main class="flex-1">
      <NuxtPage />
    </main>
  </div>
</template>
