import { Bar } from "react-chartjs-2";

import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend,
  Title,
} from "chart.js";

ChartJS.register(
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend,
  Title,
);

export default function ChartRenderer({ chartData }) {
  if (!chartData || !chartData.labels || !chartData.values) {
    return null;
  }

  const data = {
    labels: chartData.labels,

    datasets: [
      {
        label: chartData.y_label || "Analytics",

        data: chartData.values,

        borderWidth: 1,
      },
    ],
  };

  const options = {
    responsive: true,

    maintainAspectRatio: false,

    plugins: {
      legend: {
        display: true,
      },

      title: {
        display: true,
        text: "Analytics Visualization",
      },
    },

    scales: {
      x: {
        title: {
          display: true,
          text: chartData.x_label || "Category",
        },
      },

      y: {
        title: {
          display: true,
          text: chartData.y_label || "Value",
        },

        beginAtZero: true,
      },
    },
  };

  return (
    <div
      className="chart-container"
      style={{
        width: "500px",
        height: "300px",
        marginTop: "20px",
        background: "#ffffff",
        padding: "16px",
        borderRadius: "12px",
      }}
    >
      <Bar data={data} options={options} />
    </div>
  );
}
