<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "defaultValue": 2,
  "items": [{"date":"Mar 15, 2025","title":"Project Kickoff","description":"Kicked off the project with team alignment. Set up project milestones and allocated resources.","icon":"i-lucide-rocket"},{"date":"Mar 22 2025","title":"Design Phase","description":"User research and design workshops. Created wireframes and prototypes for user testing.","icon":"i-lucide-palette"},{"date":"Mar 29 2025","title":"Development Sprint","description":"Frontend and backend development. Implemented core features and integrated with APIs.","icon":"i-lucide-code"},{"date":"Apr 5 2025","title":"Testing & Deployment","description":"QA testing and performance optimization. Deployed the application to production.","icon":"i-lucide-check-circle"}],
  "class": "w-96"
})
</script>

<template>
  <UTimeline v-bind="demoProps" />
</template>
