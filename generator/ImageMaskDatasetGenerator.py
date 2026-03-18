# Copyright 2026 antillia.com Toshiyuki Arai
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# 2026/03/18 ImageMaskDatasetGenerator.py

import os
import sys
import io
import shutil
import glob
import nibabel as nib
import numpy as np
import traceback
import cv2

class ImageMaskDatasetGenerator:

  def __init__(self, size=512):
    self.size   = 512
    self.RESIZE = (780, 512)
    
    self.file_format= ".png"
    
  def generate(self, image_file_pattern, mask_file_pattern, output_images_dir, output_masks_dir):
    image_files = sorted(glob.glob(image_file_pattern ))
    mask_files  = sorted(glob.glob(mask_file_pattern  ))
    self.output_images_dir = output_images_dir
    self.output_masks_dir  = output_masks_dir
    
    index = 1000

    l1 = len(mask_files)
    l2 = len(image_files)
    print("--- l1: {} l2: {}".format(l1, l2))
    if l1 != l2:
      raise Exception("Unmatched number of seg_files and image_files ")
    for i in range(l1):
      index += 1
      #input("HIT")
      self.generate_mask_files(mask_files[i],  index, output_masks_dir) 
      self.generate_image_files(image_files[i],index, output_images_dir)

  
  def normalize(sel, img):
    min1, max1 = img.min(), img.max()
    if max1 > min1:
      img = (img - min1) / (max1 - min1) * 255.0
    else:
      img = img * 0
    img = img.astype("uint8")
    return img

  def crop_square_region(self, img):
    h, w = img.shape[:2]
    x1 = (w - self.size)//2
    x2 = x1 + self.size
    img = img[0:self.size, x1:x2]
    return img


  def generate_image_files(self, niigz_file, index, output_images_dir):
    nii = nib.load(niigz_file)
    fdata  = nii.get_fdata()
   
    print("=== image shape {}".format(fdata.shape))
    (h, w, d, c) = fdata.shape
    #input("HIT")
    for i in range(d):
      if c == 1:
        img = fdata[:,:, i,0]
        print("Image shape", img.shape)
        filename  = str(index) + "_" + str(i) + self.file_format
        filepath  = os.path.join(self.output_images_dir, filename)
        corresponding_mask_file = os.path.join(self.output_masks_dir, filename)
        if os.path.exists(corresponding_mask_file):
          img  = self.normalize(img) 
          img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
           
          img = cv2.resize(img, self.RESIZE)
          img = self.crop_square_region(img)
        
          cv2.imwrite(filepath, img)
          print("=== Saved {}".format(filepath))
        else:
         print("=== Skipped {}".format(filepath))

  def generate_mask_files(self, niigz_file, index, output_masks_dir ):
    nii = nib.load(niigz_file)
    fdata  = nii.get_fdata()
    print("=== mask shape {}".format(fdata.shape))
   
    (h, w, d, c) = fdata.shape
    #input("HIT")
    
    for i in range(d):
      if c == 1:
        img = fdata[:,:, i,0]

        filename  = str(index) +"_" + str(i) + self.file_format
        filepath  = os.path.join(output_masks_dir, filename)
      
        if img.any() >0:
          img = self.colorize_mask(img)
          img = img.astype('uint8')
          img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
      
          img = cv2.resize(img, self.RESIZE)
          img = self.crop_square_region(img)

          cv2.imwrite(filepath, img)
          print("=== Saved {}".format(filepath))

        else:
          print("=== Skipped {}".format(filepath))


  def colorize_mask(self, mask):
    shp = mask.shape
    # initialize output to zeros
    colorized = np.zeros((shp[0], shp[1], 3), dtype=np.float32)
    """
    3 Labels
      1: CSF
      2: Gray Matter
      3: White Matter
    """
    colorized[np.equal(mask,1)] = (40,40,180)  #bgr brown
    colorized[np.equal(mask,2)] = (40,128,40)  #bgr dark green
    colorized[np.equal(mask,3)] = (0,255,255)  #bgr yellow

    return colorized


if __name__ == "__main__":
  try:
    image_file_pattern = "./IBSR_nifti_stripped/*/IBSR_*_ana_strip.nii.gz"
    #mask_file_pattern   = "./IBSR_nifti_stripped/*/IBSR_*_seg_ana.nii.gz"

    # For simplicity, we use 3 (TRI) segmetation mask
    mask_file_pattern  = "./IBSR_nifti_stripped/*/IBSR_*_segTRI_ana.nii.gz"

    output_dir         = "./IBSR-TRI-Brain-Tissue-master/"

    if os.path.exists(output_dir):
      shutil.rmtree(output_dir)
    os.makedirs(output_dir)

    output_images_dir = os.path.join(output_dir, "images")
    output_masks_dir  = os.path.join(output_dir, "masks")

    os.makedirs(output_images_dir)  
    os.makedirs(output_masks_dir)

    generator = ImageMaskDatasetGenerator(size=512)
    
    generator.generate(image_file_pattern, mask_file_pattern, output_images_dir, output_masks_dir)

  except:
    traceback.print_exc()

 
