export default function SourceTrace({ sources }) {
  if (!sources || sources.length === 0) return null;

  return (
    <div className="source-trace">
      <h3>Source Trace</h3>

      {sources.map((source, index) => (
        <div key={index} className="source-item">
          {source}
        </div>
      ))}
    </div>
  );
}
