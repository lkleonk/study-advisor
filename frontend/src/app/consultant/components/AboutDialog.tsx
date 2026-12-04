"use client";

import Button from "@mui/material/Button";
import Dialog from "@mui/material/Dialog";
import DialogActions from "@mui/material/DialogActions";
import DialogContent from "@mui/material/DialogContent";
import DialogTitle from "@mui/material/DialogTitle";
import Link from "@mui/material/Link";
import Typography from "@mui/material/Typography";

// Public GitHub identities, not private contact data, so they live here rather
// than in the build environment like the Impressum address. An author without a
// name is shown by GitHub handle only.
const AUTHORS: { name?: string; github: string }[] = [
  { name: "Leon Koch", github: "lkleonk" },
  { github: "0m3re" },
];

type AboutDialogProps = {
  open: boolean;
  onClose: () => void;
};

export function AboutDialog({ open, onClose }: AboutDialogProps) {
  return (
    <Dialog open={open} onClose={onClose} fullWidth maxWidth="xs" aria-labelledby="about-title">
      <DialogTitle id="about-title">About us</DialogTitle>
      <DialogContent>
        <Typography variant="body2" sx={{ mb: 1 }}>
          Modulio was built by two M.Sc. Informatik students at Freie Universität Berlin:
        </Typography>
        <Typography component="ul" variant="body2" sx={{ mt: 0, mb: 1.5, pl: 2.5 }}>
          {AUTHORS.map((author) => (
            <li key={author.github}>
              {author.name && `${author.name} (`}
              <Link
                href={`https://github.com/${author.github}`}
                target="_blank"
                rel="noopener noreferrer"
              >
                GitHub: {author.github}
              </Link>
              {author.name && ")"}
            </li>
          ))}
        </Typography>
        <Typography variant="body2" sx={{ mb: 1.5 }}>
          It is a non-commercial project. We don&apos;t make any money with it.
        </Typography>
        <Typography variant="body2" sx={{ color: "text.secondary" }}>
          Modulio is an unofficial tool and not an official service of FU Berlin.
        </Typography>
      </DialogContent>
      <DialogActions>
        <Button onClick={onClose} autoFocus>
          Close
        </Button>
      </DialogActions>
    </Dialog>
  );
}
