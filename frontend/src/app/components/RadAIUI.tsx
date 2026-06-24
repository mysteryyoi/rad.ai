import React from "react";
import styles from "./RadAIUI.module.css";

const RadAIUI = () => {
  return (
    <div className={styles.container}>

      {/* Left Panel */}
      <div className={styles.panel}>
        <h2>Patient information</h2>

        <input type="text" placeholder="Name" className={styles.input} />
        <input type="text" placeholder="Age" className={styles.input} />

        <select className={`${styles.input} ${styles.inputSelect}`}>
          <option>Sex</option>
          <option>Male</option>
          <option>Female</option>
        </select>

        <select className={`${styles.input} ${styles.inputSelect}`}>
          <option>Scan Type</option>
          <option>Chest X-ray</option>
        </select>

        <div className={styles.dropzone}>
          Drag & drop films here, or <span>Browse</span>
        </div>

        <div
          className={styles.dropzone}
          style={{ padding: "30px 20px", marginTop: "16px" }}
        >
          Drag your films here, or <span>Browse</span>
        </div>
      </div>

      {/* Center Panel */}
      <div className={styles.centerPanel}>
        <img src="/xray.png" alt="Chest X-ray" className={styles.xrayImg} />

        <div className={styles.diagnosisOverlay}>
          <h2 className={styles.diagnosisTitle}>AI Diagnosis</h2>

          <div className={styles.result}>
            <div className={styles.label}>
              <span>Pneumonia</span> <span>80%</span>
            </div>
            <div className={styles.barBg}>
              <div className={`${styles.barFill} ${styles.pneumonia}`} />
            </div>
          </div>

          <div className={styles.result}>
            <div className={styles.label}>
              <span>Normal</span> <span>18%</span>
            </div>
            <div className={styles.barBg}>
              <div className={`${styles.barFill} ${styles.normal}`} />
            </div>
          </div>

          <div className={styles.findings}>
            <strong>Findings</strong>
            <br />
            Opacity observed in the right lower lung zone, suggestive of
            pneumonia.
          </div>

          <button className={styles.btnPrimary}>
            Generate Initial Report
          </button>
        </div>
      </div>

      {/* Right Panel */}
      <div className={styles.panel}>
        <h2>AI Generated report</h2>

        <button className={styles.btnSecondary}>Edit artex</button>
        <button className={styles.btnSecondary}>Chat with medical AI</button>

        <div className={styles.reportBox}>
          AI-generated report will appear here once you generate it...
        </div>

        <input
          type="text"
          className={styles.chatInput}
          placeholder="Type your question"
        />

        <button className={styles.btnPrimary}>Confirm & Print Report</button>
      </div>
    </div>
  );
};

export default RadAIUI;
