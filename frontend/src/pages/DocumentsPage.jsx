export default function DocumentsPage() {
  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Documents</h1>
          <p>Upload and manage knowledge base files.</p>
        </div>
      </div>

      <div className="card upload-card">
        <div className="upload-box">
          <p>Drag and drop files here</p>
          <button className="primary-btn">Choose Files</button>
        </div>
      </div>

      <div className="card file-list">
        <div className="file-row"><span>pricing.pdf</span><span>2.1 MB</span></div>
        <div className="file-row"><span>faq.docx</span><span>540 KB</span></div>
        <div className="file-row"><span>support-guide.pdf</span><span>1.4 MB</span></div>
      </div>
    </div>
  );
}
