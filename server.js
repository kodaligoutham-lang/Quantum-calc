import express from 'express';
import cors from 'cors';
import { execFile } from 'child_process';
import fs from 'fs/promises';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const app = express();
const PORT = process.env.PORT || 3001;

app.use(cors());
app.use(express.json());

// Serve static frontend in production
app.use(express.static(path.join(__dirname, 'dist')));

app.post('/api/run', async (req, res) => {
  try {
    const { code } = req.body;
    if (!code) {
      return res.status(400).json({ error: 'No Python code provided' });
    }

    // Write code to a temporary file
    const tempFileName = `temp_run_${Date.now()}.py`;
    const tempFilePath = path.join(__dirname, tempFileName);
    await fs.writeFile(tempFilePath, code);

    // Execute using the provided PYTHON_CMD (for Docker) or fallback to local venv
    const venvPythonPath = process.env.PYTHON_CMD || path.join(__dirname, 'venv', 'bin', 'python');
    
    execFile(venvPythonPath, [tempFilePath], async (error, stdout, stderr) => {
      // Clean up the temp file after execution starts
      try {
        await fs.unlink(tempFilePath);
      } catch (cleanupErr) {
        console.error('Failed to cleanup temp file:', cleanupErr);
      }

      if (error) {
        // We still return stderr as result, so the user sees the error
        console.error(`Execution error: ${error.message}`);
        return res.status(500).json({ 
          error: 'Execution Failed', 
          details: stderr || error.message,
          output: stdout
        });
      }

      res.json({ output: stdout });
    });
  } catch (err) {
    console.error('Server error:', err);
    res.status(500).json({ error: 'Internal Server Error' });
  }
});

// Catch-all route to serve the React app
app.use((req, res) => {
  res.sendFile(path.join(__dirname, 'dist', 'index.html'));
});

app.listen(PORT, () => {
  console.log(`Backend server running on http://localhost:${PORT}`);
});
