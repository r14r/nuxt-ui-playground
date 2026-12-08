<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{ content: string }>()

function escapeHtml(value: string) {
  return value
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;')
}

function inlineMarkdown(value: string) {
  return escapeHtml(value)
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
    .replace(/__([^_]+)__/g, '<strong>$1</strong>')
    .replace(/(?<!\*)\*([^*]+)\*(?!\*)/g, '<em>$1</em>')
    .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>')
}

function renderMarkdown(source: string) {
  const lines = source.replace(/\r\n/g, '\n').split('\n')
  const output: string[] = []
  let paragraph: string[] = []
  let listType: 'ul' | 'ol' | null = null
  let inCode = false
  let codeLanguage = ''
  let codeLines: string[] = []

  const flushParagraph = () => {
    if (!paragraph.length) return
    output.push(`<p>${inlineMarkdown(paragraph.join('\n')).replace(/\n/g, '<br>')}</p>`)
    paragraph = []
  }
  const closeList = () => {
    if (!listType) return
    output.push(`</${listType}>`)
    listType = null
  }
  const flushCode = () => {
    const languageClass = codeLanguage ? ` class="language-${escapeHtml(codeLanguage)}"` : ''
    output.push(`<pre><code${languageClass}>${escapeHtml(codeLines.join('\n'))}</code></pre>`)
    codeLines = []
    codeLanguage = ''
  }

  for (const line of lines) {
    const fence = line.match(/^```\s*([^\s]*)\s*$/)
    if (fence) {
      flushParagraph(); closeList()
      if (inCode) flushCode()
      else codeLanguage = fence[1] || ''
      inCode = !inCode
      continue
    }
    if (inCode) { codeLines.push(line); continue }

    if (!line.trim()) { flushParagraph(); closeList(); continue }

    const heading = line.match(/^(#{1,6})\s+(.+)$/)
    if (heading) {
      flushParagraph(); closeList()
      const level = heading[1].length
      output.push(`<h${level}>${inlineMarkdown(heading[2])}</h${level}>`)
      continue
    }

    const quote = line.match(/^>\s?(.*)$/)
    if (quote) {
      flushParagraph(); closeList()
      output.push(`<blockquote>${inlineMarkdown(quote[1])}</blockquote>`)
      continue
    }

    const unordered = line.match(/^\s*[-*+]\s+(.+)$/)
    if (unordered) {
      flushParagraph()
      if (listType !== 'ul') { closeList(); output.push('<ul>'); listType = 'ul' }
      output.push(`<li>${inlineMarkdown(unordered[1])}</li>`)
      continue
    }

    const ordered = line.match(/^\s*\d+[.)]\s+(.+)$/)
    if (ordered) {
      flushParagraph()
      if (listType !== 'ol') { closeList(); output.push('<ol>'); listType = 'ol' }
      output.push(`<li>${inlineMarkdown(ordered[1])}</li>`)
      continue
    }

    closeList()
    paragraph.push(line)
  }

  if (inCode) flushCode()
  flushParagraph(); closeList()
  return output.join('\n')
}

const html = computed(() => renderMarkdown(props.content || ''))
</script>

<template>
  <div class="markdown-response" v-html="html" />
</template>

<style scoped>
.markdown-response :deep(h1), .markdown-response :deep(h2), .markdown-response :deep(h3),
.markdown-response :deep(h4), .markdown-response :deep(h5), .markdown-response :deep(h6) {
  margin: 1.1rem 0 .55rem;
  font-weight: 650;
  line-height: 1.25;
}
.markdown-response :deep(h1) { font-size: 1.5rem; }
.markdown-response :deep(h2) { font-size: 1.3rem; }
.markdown-response :deep(h3) { font-size: 1.15rem; }
.markdown-response :deep(p) { margin: .6rem 0; line-height: 1.75; }
.markdown-response :deep(ul), .markdown-response :deep(ol) { margin: .6rem 0; padding-left: 1.5rem; }
.markdown-response :deep(ul) { list-style: disc; }
.markdown-response :deep(ol) { list-style: decimal; }
.markdown-response :deep(li) { margin: .25rem 0; }
.markdown-response :deep(blockquote) { margin: .75rem 0; border-left: 3px solid var(--ui-border-accented); padding-left: .9rem; color: var(--ui-text-muted); }
.markdown-response :deep(code) { border-radius: .35rem; background: var(--ui-bg-elevated); padding: .1rem .3rem; font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: .9em; }
.markdown-response :deep(pre) { margin: .8rem 0; overflow-x: auto; border: 1px solid var(--ui-border); border-radius: .5rem; background: var(--ui-bg-elevated); padding: .85rem; }
.markdown-response :deep(pre code) { background: transparent; padding: 0; }
.markdown-response :deep(a) { color: var(--ui-primary); text-decoration: underline; text-underline-offset: 2px; }
.markdown-response :deep(strong) { font-weight: 650; }
</style>
