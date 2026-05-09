import { ClipLoader } from "react-spinners";

export default function LoadingAnimation() {
  return (
    <div className="loading-container">
      <ClipLoader size={40} />
      <p>Analyzing multiple data sources...</p>
    </div>
  );
}
