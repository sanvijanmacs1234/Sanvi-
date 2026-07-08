import React from 'react';
import { FiDownload } from 'react-icons/fi';
import { motion } from 'framer-motion';
import { GeneratedImage } from '../types';

interface ImageGalleryProps {
  images: GeneratedImage[];
}

export const ImageGallery: React.FC<ImageGalleryProps> = ({ images }) => {
  const downloadImage = (imageUrl: string, filename: string) => {
    const link = document.createElement('a');
    link.href = imageUrl;
    link.download = filename;
    link.click();
  };

  return (
    <div className="image-gallery">
      <h2>🎨 Generated Images</h2>
      {images.length === 0 ? (
        <div className="empty-gallery">
          <p>Your generated images will appear here</p>
        </div>
      ) : (
        <div className="gallery-grid">
          {images.map((image, idx) => (
            <motion.div
              key={image.id}
              className="gallery-item"
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.3, delay: idx * 0.1 }}
            >
              <div className="image-wrapper">
                <img src={image.url} alt={image.prompt} />
                <div className="image-overlay">
                  <button
                    className="gallery-button download"
                    onClick={() => downloadImage(image.url, `${image.id}.png`)}
                    title="Download"
                  >
                    <FiDownload />
                  </button>
                </div>
              </div>
              <div className="image-info">
                <p className="image-prompt">{image.prompt}</p>
                {image.quote && (
                  <p className="image-quote">"{image.quote}"</p>
                )}
                {image.author && (
                  <p className="image-author">— {image.author}</p>
                )}
              </div>
            </motion.div>
          ))}
        </div>
      )}
    </div>
  );
};
