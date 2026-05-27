import ReactMarkdown from "react-markdown"
import remarkGfm from "remark-gfm"

export default function MarkdownRenderer({ content }) {
  return (
    <div className="prose prose-sm dark:prose-invert max-w-none 
        prose-table:border prose-table:border-collapse prose-th:border prose-td:border 
        prose-th:p-2 prose-td:p-2 prose-th:bg-muted"
    >
      <ReactMarkdown remarkPlugins={[remarkGfm]}>
        {content}
      </ReactMarkdown>
    </div>
  )
}
