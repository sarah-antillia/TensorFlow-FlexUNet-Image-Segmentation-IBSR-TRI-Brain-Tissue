<h2>TensorFlow-FlexUNet-Image-Segmentation-IBSR-TRI-Brain-Tissue (2026/03/18)</h2>
Sarah T.  Arai<br>
Software Laboratory antillia.com<br><br>
This is the first experiment of Image Segmentation for <b>IBSR (Internet Brain Segmentation Repository) Brain Tissue 3 classes</b>  based on our <a href="./src/TensorFlowFlexUNet.py">TensorFlowFlexUNet</a> 
(TensorFlow Flexible UNet Image Segmentation Model for Multiclass), 
and a 512x512 pixels PNG 
<a href="https://drive.google.com/file/d/1REzgUWJuGeT2E1qYe5GsYQanRsmMbXmx/view?usp=sharing">
<b>IBSR-TRI-Brain-Tissue-ImageMask-Dataset.zip</b></a> which was derived by us from <br><br>
<a href="https://www.nitrc.org/frs/download.php/5731/IBSR_V2.0_nifti_stripped.tgz">IBSR_V2.0_nifti_stripped.tgz</a>
on  
<a href="https://www.nitrc.org/frs/?group_id=48">
<b>IBSR (Internet Brain Segmentation Repository)</b> </a>
<br><br>
<hr>
<b>Actual Image Segmentation for IBSR-TRI-Brain-Tissue Images of  512x512 pixels </b><br>
As shown below, the inferred masks predicted by our segmentation model trained by the dataset appear similar to the ground truth masks.
<br><br>
<b>class color map = {CerebroSpinal Fluid (CSF):brown, Grey Matter (GM):green, White Matter (WM):yellow}</b>
<br><br>
<table>
<tr>
<th>Input: image</th>
<th>Mask (ground_truth)</th>
<th>Prediction: inferred_mask</th>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/images/1008_103.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/masks/1008_103.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test_output/1008_103.png" width="320" height="auto"></td>
</tr>

<tr>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/images/1009_139.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/masks/1009_139.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test_output/1009_139.png" width="320" height="auto"></td>
</tr>

<tr>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/images/1012_140.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/masks/1012_140.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test_output/1012_140.png" width="320" height="auto"></td>
</tr>
</table>
<hr>
<br>
<h3>1  Dataset Citation</h3>
The dataset used here was derived from 
<a href="https://www.nitrc.org/frs/download.php/5731/IBSR_V2.0_nifti_stripped.tgz">IBSR_V2.0_nifti_stripped.tgz</a>
on  
<a href="https://www.nitrc.org/frs/?group_id=48">
<b>IBSR (Internet Brain Segmentation Repository)</b> </a><br><br>
The following explanation was taken from <a href="https://www.nitrc.org/plugins/mwiki/index.php/ibsr:MainPage">
Internet Brain Segmentation Repository Internet Brain Segmentation Repository</a>

<br><br>
<b>Internet Brain Segmentation Repository</b><br>
The IBSR was originally supported by the NIH under Grant number 1 R01 NS34189-01 from the National Institute of Neurological Disorders and Stroke (NINDS). This grant funds research in MR brain segmentation by researchers at Boston University, Draper Laboratory, Northeastern University, Massachusetts Institute of Technology, and Massachusetts General Hospital / Harvard Medical School.  Since the original web site is no longer fully functional, all data will be released here.
<br><br>
<b>Data available includes:</b><br>
<ul>
<li>Registered multi-echo scan</li>
<li>Adult Male: T1-weighted MR Image data with complete expert segmentations</li>
<li>5 year old Child: T1-weighted MR Image data with complete expert segmentations</li>
<li>20 Normal Subjects: T1-weighted MR Image data with gray/white/other expert segmentations (3.1mm slice thickness)</li>
<li>2 Tumor patients: various scans over time</li>
<li>18 Scans: T1-weighted MR Image data with expert segmentations of 43 individual structures (1.5mm slice thickness)</li>
</ul>
<br>
<b>License</b><br>
Free For Non-Commercial Use Only.
<br>
<br>
<h3>
2 IBSR-TRI-Brain-Tissue ImageMask Dataset
</h3>
 If you would like to train this IBSR-TRI-Brain-Tissue Segmentation model by yourself,
please down load our dataset 
 <a href="https://drive.google.com/file/d/1REzgUWJuGeT2E1qYe5GsYQanRsmMbXmx/view?usp=sharing">
<b>IBSR-TRI-Brain-Tissue-ImageMask-Dataset.zip</b></a>
 (Free For Non-Commercial Use Only), expand the downloaded, and put it under <b>./dataset/</b> to be:
<pre>
./dataset
└─IBSR-TRI-Brain-Tissue
    ├─test
    │   ├─images
    │   └─masks
    ├─train
    │   ├─images
    │   └─masks
    └─valid
        ├─images
        └─masks
</pre>
<b>IBSR-TRI-Brain-Tissue Statistics</b><br>
<img src ="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/IBSR-TRI-Brain-Tissue_Statistics.png" width="512" height="auto"><br>
<br>
As shown above, the number of images of train and valid datasets is not so large to use for a training set of our segmentation model.
<br><br>
We generated our PNG dataset from the following <b>NIfTI</b> files of 18 subjects in <b>IBSR_nifti_stripped</b> folder by using a simple Python 
 script <a href="./generator/ImageMaskDatasetGenerator.py">ImageMaskDatasetGenerator.py</a>.
 <br>
<pre>
  image_file_pattern = "./IBSR_nifti_stripped/*/IBSR_*_ana_strip.nii.gz"
  mask_file_pattern  = "./IBSR_nifti_stripped/*/IBSR_*_segTRI_ana.nii.gz"
</pre>
<br>
You may generate a more complex multiclass ImageMask dataset by using the following NIfTI files in a similar way to the above.<br>
<pre>
  mask_file_pattern   = "./IBSR_nifti_stripped/*/IBSR_*_seg_ana.nii.gz"
</pre>
<br>
<b>Train_images_sample</b><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/train_images_sample.png" width="1024" height="auto">
<br>
<b>Train_masks_sample</b><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/train_masks_sample.png" width="1024" height="auto">
<br>
<h3>
3 Train TensorflowFlexUNet Model
</h3>
 We trained IBSR-TRI-Brain-Tissue TensorflowFlexUNet Model by using the following
<a href="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/train_eval_infer.config"> <b>train_eval_infer.config</b></a> file. <br>
Please move to ./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue, and run the following bat file.<br>
<pre>
>1.train.bat
</pre>
, which simply runs the following command.<br>
<pre>
>python ../../../src/TensorFlowFlexUNetTrainer.py ./train_eval_infer.config
</pre>
<hr>
<b>Model parameters</b><br>
Defined a small <b>base_filters=16</b> and a large <b>base_kernels=(11,11)</b> for the first Conv Layer of Encoder Block of 
<a href="./src/TensorFlowFlexUNet.py">TensorFlowFlexUNet.py</a> 
and a large num_layers (including a bridge between Encoder and Decoder Blocks).
<pre>
[model]
image_width    = 512
image_height   = 512
image_channels = 3
input_normalize = True
normalization  = False
num_classes    = 4
base_filters   = 16
base_kernels  = (11,11)
num_layers    = 8
dropout_rate   = 0.05
dilation       = (1,1)
</pre>
<b>Learning rate</b><br>
Defined a small learning rate.  
<pre>
[model]
learning_rate  = 0.00007
</pre>
<b>Loss and metrics functions</b><br>
Specified "categorical_crossentropy" and "dice_coef_multiclass".<br>
<pre>
[model]
loss           = "categorical_crossentropy"
metrics        = ["dice_coef_multiclass"]
</pre>
<b >Learning rate reducer callback</b><br>
Enabled learing_rate_reducer callback, and a small reducer_patience.
<pre> 
[train]
learning_rate_reducer = True
reducer_factor     = 0.5
reducer_patience   = 4
</pre>
<b>Early stopping callback</b><br>
Enabled early stopping callback with patience parameter.
<pre>
[train]
patience      = 10
</pre>
<b></b><br>
<b>RGB color map</b><br>
rgb color map dict for IBSR-TRI-Brain-Tissue 1+3 classes.<br>
<pre>
[mask]
mask_file_format = ".png"
;IBSR-TRI-Brain-Tissue 1+3
;     {cerebrospinal fluid (CSF):brown, grey matter (GM):green, white matter (WM):yellow}
rgb_map = {(0,0,0):0,(180,40,40):1,(40,128,40):2,(255,255,0):3 }
</pre>
<b>Epoch change inference callbacks</b><br>
Enabled epoch_change_infer callback.<br>
<pre>
[train]
epoch_change_infer       = True
epoch_change_infer_dir   =  "./epoch_change_infer"
epoch_changeinfer        = False
epoch_changeinfer_dir    = "./epoch_changeinfer"
num_infer_images         = 6
</pre>
By using this epoch_change_infer callback, on every epoch_change, the inference procedure can be called
 for 6 images in <b>mini_test</b> folder. This will help you confirm how the predicted mask changes 
 at each epoch during your training process.<br> <br> 
<b>Epoch_change_inference output at starting (1,2,3)</b><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/epoch_change_infer_at_start.png" width="1024" height="auto"><br>
<br>
<b>Epoch_change_inference output at middle-point (46,47,48)</b><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/epoch_change_infer_at_middlepoint.png" width="1024" height="auto"><br>
<br>
<b>Epoch_change_inference output at ending (93,94,95)</b><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/epoch_change_infer_at_end.png" width="1024" height="auto"><br>
<br>
In this experiment, the training process was stopped at epoch 95 by EarlyStoppingCallback.<br><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/train_console_output_at_epoch95.png" width="1024" height="auto"><br>
<br>
<a href="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/eval/train_metrics.csv">train_metrics.csv</a><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/eval/train_metrics.png" width="520" height="auto"><br>
<br>
<a href="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/eval/train_losses.csv">train_losses.csv</a><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/eval/train_losses.png" width="520" height="auto"><br>
<br>
<h3>
4 Evaluation
</h3>
Please move to a <b>./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue</b> folder, and run the following bat file to evaluate TensorflowFlexUNet model for IBSR-TRI-Brain-Tissue.<br>
<pre>
>./2.evaluate.bat
</pre>
This bat file simply runs the following command.
<pre>
>python ../../../src/TensorFlowFlexUNetEvaluator.py  ./train_eval_infer.config
</pre>
Evaluation console output:<br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/evaluate_console_output_at_epoch95.png" width="1024" height="auto">
<br><br>Image-Segmentation-IBSR-TRI-Brain-Tissue
<a href="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/evaluation.csv">evaluation.csv</a><br>
The loss (categorical_crossentropy) to this IBSR-TRI-Brain-Tissue/test was low, and dice_coef_multiclass high as shown below.
<br>
<pre>
categorical_crossentropy,0.0379
dice_coef_multiclass,0.9809
</pre>
<br>
<h3>
5 Inference
</h3>
Please move to a <b>./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue</b> folder, and run the following bat file to infer segmentation regions for images by the Trained-TensorflowFlexUNet model for IBSR-TRI-Brain-Tissue.<br>
<pre>
>./3.infer.bat
</pre>
This simply runs the following command.
<pre>
>python ../../../src/TensorFlowFlexUNetInferencer.py ./train_eval_infer.config
</pre>
<hr>
<b>mini_test_images</b><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/mini_test_images.png" width="1024" height="auto"><br>
<b>mini_test_mask(ground_truth)</b><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/mini_test_masks.png" width="1024" height="auto"><br>
<hr>
<b>Inferred test masks</b><br>
<img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/asset/mini_test_output.png" width="1024" height="auto"><br>
<br>
<hr>
<b>Enlarged images and masks for  IBSR-TRI-Brain-Tissue  Images of 512x512 pixels</b><br>
As shown below, the inferred masks predicted by our segmentation model trained by the dataset appear similar to the ground truth masks.
<br><br>
<b>class color map = {CerebroSpinal Fluid (CSF):brown, Grey Matter (GM):green, White Matter (WM):yellow}</b>
<br>
<br>
<table>
<tr>
<th>Input: image</th>
<th>Mask (ground_truth)</th>
<th>Prediction: inferred_mask</th>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/images/1002_86.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/masks/1002_86.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test_output/1002_86.png" width="320" height="auto"></td>
</tr>

<tr>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/images/1004_93.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/masks/1004_93.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test_output/1004_93.png" width="320" height="auto"></td>
</tr>

<tr>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/images/1006_127.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/masks/1006_127.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test_output/1006_127.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/images/1008_112.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/masks/1008_112.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test_output/1008_112.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/images/1008_149.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/masks/1008_149.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test_output/1008_149.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/images/1012_140.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test/masks/1012_140.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/IBSR-TRI-Brain-Tissue/mini_test_output/1012_140.png" width="320" height="auto"></td>
</tr>
</table>
<hr>
<br>
<h3>
References
</h3>
<b>1. Image Similarity and Tissue Overlaps as Surrogates for Image Registration Accuracy: Widely Used but Unreliable</b><br>
Torsten Rohlfing<br>
<a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC3274625/">https://pmc.ncbi.nlm.nih.gov/articles/PMC3274625/</a>
<!--
<a href="https://ieeexplore.ieee.org/document/5977031">https://ieeexplore.ieee.org/document/5977031</a>
 -->
<br><br>
<b>2. General Brain Segmentation Method and Utilizationr</b><br>
Center for Morphometric Analysis<br>
Massachusetts General Hospital<br>
<a href="https://www.nmr.mgh.harvard.edu/~nikos/Public/CMA/CMA-Segmentation-Manual.pdf">
https://www.nmr.mgh.harvard.edu/~nikos/Public/CMA/CMA-Segmentation-Manual.pdf
</a>
<br><br>
<b>3. Automatic brain tissue segmentation based on graph filter</b><br>
Youyong Kong, Xiaopeng Chen, Jiasong Wu, Pinzheng Zhang, Yang Chen & Huazhong Shu <br>
<a href="https://link.springer.com/article/10.1186/s12880-018-0252-x?fromPaywallRec=true">
https://link.springer.com/article/10.1186/s12880-018-0252-x?fromPaywallRec=true
</a>
<br><br>
<b>4. IBSR18-brain-tissue-segmentation</b><br>
ABDELRAHMAN HABIB<br>
<a href="https://github.com/abdel-habib/IBSR18-brain-tissue-segmentation">
https://github.com/abdel-habib/IBSR18-brain-tissue-segmentation
</a>
<br>
<br>
<b>5. TensorFlow-FlexUNet-Image-Segmentation-Brain-Tissue</b><br>
Toshiyuki Arai <br>
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Brain-Tissue">
https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Brain-Tissue
</a>
<br>
<br>
<b>6. TensorFlow-FlexUNet-Image-Segmentation-Model</b><br>
Toshiyuki Arai <br>
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model">
https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model
</a>
<br>
<br>
