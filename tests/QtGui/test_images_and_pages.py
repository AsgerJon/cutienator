"""
TestImagesAndPages writes images, films, drawings and PDF files into a folder
of its own and reads them back. By hand: Charon leaves what works on files to
it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
import struct
import sys
import zlib

from cutienator.QtCore import QBuffer, QEventLoop, QIODevice, QPointF, QRect
from cutienator.QtCore import QSize, QTimer, QUuid
from cutienator.QtGui import QColor, QGuiApplication, QImage
from cutienator.QtGui import QImageIOHandler, QImageReader, QImageWriter
from cutienator.QtGui import QMovie, QPagedPaintDevice, QPageSize, QPainter
from cutienator.QtGui import QPdfWriter, QPicture

from tests.in_folder import InFolder

RED, BLUE = QColor(255, 0, 0), QColor(0, 0, 255)


def film(loops: int = 0) -> bytes:
  """Gives a film in GIF of one dot, red and then blue, a tenth of a second
  each. None of its loops means for ever."""
  out = b'GIF89a' + struct.pack('<HHBBB', 1, 1, 0x80, 0, 0)
  out += bytes((255, 0, 0, 0, 0, 255))
  out += b'\x21\xff\x0bNETSCAPE2.0\x03\x01' + struct.pack('<HB', loops, 0)
  for dot in (0x44, 0x4c):
    out += b'\x21\xf9\x04\x04' + struct.pack('<HBB', 10, 0, 0)
    out += b'\x2c' + struct.pack('<HHHHB', 0, 0, 1, 1, 0)
    out += bytes((2, 2, dot, 1, 0))
  return out + b'\x3b'


class TestImagesAndPages(InFolder):
  """QImageReader, QImageWriter, QMovie, QPicture and QPdfWriter."""

  @classmethod
  def setUpClass(cls) -> None:
    """Films and pages need an application."""
    super().setUpClass()
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  @staticmethod
  def picture(width: int = 4, height: int = 3) -> QImage:
    """Gives an image, red but for one blue dot."""
    one = QImage(width, height, QImage.Format.Format_RGB32)
    one.fill(RED)
    one.setPixelColor(1, 2, BLUE)
    return one

  def test_written_and_read(self) -> None:
    """A PNG, with a word in it, which Python can read too."""
    writer = QImageWriter('a.png')
    self.assertEqual(writer.fileName(), 'a.png')
    writer.setText('Title', 'Dots')
    self.assertTrue(writer.canWrite())
    self.assertTrue(writer.write(self.picture()), writer.errorString())
    data = self.read('a.png')
    self.assertEqual(data[:8], b'\x89PNG\r\n\x1a\n')
    self.assertEqual(struct.unpack('>II', data[16:24]), (4, 3))
    reader = QImageReader('a.png')
    self.assertTrue(reader.canRead())
    self.assertEqual(bytes(reader.format()), b'png')
    self.assertEqual(reader.size(), QSize(4, 3))
    self.assertEqual([*reader.textKeys()], ['Title'])
    self.assertEqual(reader.text('Title'), 'Dots')
    self.assertFalse(reader.supportsAnimation())
    image = reader.read()
    self.assertEqual(image.pixelColor(1, 2), BLUE)
    self.assertEqual(image.pixelColor(0, 0), RED)
    self.assertEqual(
        bytes(QImageReader.imageFormat('a.png')), b'png')
    self.assertIn(b'png', [
        bytes(each) for each in QImageReader.supportedImageFormats()])
    formats = QImageWriter.imageFormatsForMimeType(b'image/png')
    self.assertIn(b'png', [bytes(each) for each in formats])

  def test_written_by_python(self) -> None:
    """A PNG of two dots, made here byte by byte."""

    def part(name: bytes, data: bytes) -> bytes:
      """Gives one part of the file."""
      return struct.pack('>I', len(data)) + name + data + struct.pack(
          '>I', zlib.crc32(name + data))

    self.write('b.png', b'\x89PNG\r\n\x1a\n' + part(
        b'IHDR', struct.pack('>IIBBBBB', 2, 1, 8, 2, 0, 0, 0)) + part(
            b'IDAT', zlib.compress(b'\0\xff\0\0\0\0\xff')) + part(
                b'IEND', b''))
    image = QImageReader('b.png').read()
    self.assertEqual((image.width(), image.height()), (2, 1))
    self.assertEqual(
        [image.pixelColor(at, 0) for at in range(2)], [RED, BLUE])

  def test_into_memory(self) -> None:
    """Written to a device and read from it, cut and made larger."""
    device = QBuffer()
    self.assertTrue(device.open(QIODevice.OpenModeFlag.ReadWrite))
    writer = QImageWriter(device, b'bmp')
    self.assertIs(writer.device(), device)
    self.assertEqual(bytes(writer.format()), b'bmp')
    self.assertTrue(writer.write(self.picture()))
    device.seek(0)
    reader = QImageReader(device)
    self.assertIs(reader.device(), device)
    reader.setClipRect(QRect(1, 1, 2, 2))
    self.assertEqual(reader.clipRect(), QRect(1, 1, 2, 2))
    image = reader.read()
    self.assertEqual(image.size(), QSize(2, 2))
    self.assertEqual(image.pixelColor(0, 1), BLUE)
    device.seek(0)
    reader = QImageReader(device, b'bmp')
    reader.setScaledSize(QSize(8, 6))
    self.assertEqual(reader.scaledSize(), QSize(8, 6))
    self.assertEqual(reader.read().size(), QSize(8, 6))

  def test_refused(self) -> None:
    """Each says why."""
    kind = QImageReader.ImageReaderError
    reader = QImageReader('none.png')
    self.assertTrue(reader.read().isNull())
    self.assertEqual(reader.error(), kind.FileNotFoundError)
    self.assertNotEqual(reader.errorString(), '')
    self.write('c.png', b'no image at all')
    reader = QImageReader('c.png')
    self.assertFalse(reader.canRead())
    self.assertTrue(reader.read().isNull())
    writer = QImageWriter('d.hay')
    self.assertFalse(writer.write(self.picture()))
    self.assertEqual(writer.error(),
                     QImageWriter.ImageWriterError.UnsupportedFormatError)

  def test_choices(self) -> None:
    """What is set is read back."""
    writer = QImageWriter('e.jpg', b'jpg')
    writer.setQuality(90)
    self.assertEqual(writer.quality(), 90)
    writer.setOptimizedWrite(True)
    self.assertTrue(writer.optimizedWrite())
    writer.setProgressiveScanWrite(True)
    self.assertTrue(writer.progressiveScanWrite())
    turn = QImageIOHandler.Transformation.TransformationRotate90
    writer.setTransformation(turn)
    self.assertEqual(writer.transformation(), turn)
    if b'jpg' in [bytes(each)
                  for each in QImageWriter.supportedImageFormats()]:
      self.assertTrue(writer.supportsOption(
          QImageIOHandler.ImageOption.Quality))
      self.assertTrue(writer.write(self.picture(16, 8)))
      reader = QImageReader('e.jpg')
      self.assertFalse(reader.autoTransform())
      reader.setAutoTransform(True)
      self.assertTrue(reader.autoTransform())
      #  Qt turned the dots as it wrote them: nothing is left to turn.
      self.assertEqual(
          reader.transformation(),
          QImageIOHandler.Transformation.TransformationNone)
      self.assertEqual(reader.read().size(), QSize(8, 16))
    limit = QImageReader.allocationLimit()
    self.addCleanup(QImageReader.setAllocationLimit, limit)
    QImageReader.setAllocationLimit(1)
    self.assertEqual(QImageReader.allocationLimit(), 1)

  def test_film(self) -> None:
    """Picture after picture, by the reader."""
    self.write('f.gif', film())
    reader = QImageReader('f.gif')
    self.assertTrue(reader.supportsAnimation())
    self.assertEqual(reader.imageCount(), 2)
    self.assertEqual(reader.loopCount(), -1)
    seen = []
    while reader.canRead():
      seen.append(reader.read().pixelColor(0, 0))
      self.assertEqual(reader.nextImageDelay(), 100)
    self.assertEqual(seen, [RED, BLUE])

  def test_film_shown(self) -> None:
    """QMovie shows one after another, and says so."""
    self.write('f.gif', film(1))
    movie = QMovie('f.gif')
    self.assertTrue(movie.isValid(), movie.lastErrorString())
    self.assertEqual(movie.state(), QMovie.MovieState.NotRunning)
    self.assertEqual(movie.frameCount(), 2)
    #  Without a store a film goes one picture on, and no further.
    movie.setCacheMode(QMovie.CacheMode.CacheAll)
    self.assertEqual(movie.cacheMode(), QMovie.CacheMode.CacheAll)
    self.assertTrue(movie.jumpToFrame(1))
    self.assertEqual(movie.currentFrameNumber(), 1)
    self.assertEqual(movie.currentImage().pixelColor(0, 0), BLUE)
    self.assertEqual(movie.frameRect().size(), QSize(1, 1))
    movie.setSpeed(500)
    self.assertEqual(movie.speed(), 500)
    frames, states, loop = [], [], QEventLoop()
    movie.frameChanged.connect(frames.append)
    movie.stateChanged.connect(states.append)
    movie.finished.connect(loop.quit)
    QTimer.singleShot(30000, loop.quit)
    movie.start()
    self.assertEqual(movie.state(), QMovie.MovieState.Running)
    movie.setPaused(True)
    self.assertEqual(movie.state(), QMovie.MovieState.Paused)
    movie.setPaused(False)
    loop.exec()
    self.assertEqual(movie.state(), QMovie.MovieState.NotRunning)
    self.assertEqual(sorted({*frames}), [0, 1])
    self.assertEqual(states[-1], QMovie.MovieState.NotRunning)

  def test_drawing(self) -> None:
    """What was drawn is kept, and drawn again elsewhere."""
    one, painter = QPicture(), QPainter()
    self.assertTrue(one.isNull())
    self.assertTrue(painter.begin(one))
    painter.fillRect(QRect(1, 2, 1, 1), BLUE)
    self.assertTrue(painter.end())
    self.assertFalse(one.isNull())
    self.assertEqual(one.size(), len(one.data()))
    self.assertTrue(one.save('g.pic'))
    other = QPicture()
    self.assertTrue(other.load('g.pic'))
    self.assertEqual(other.data(), one.data())
    self.assertEqual(other.boundingRect(), one.boundingRect())
    third = QPicture()
    third.setData(one.data())
    for each in (one, other, third, QPicture(one)):
      image = self.picture()
      image.fill(RED)
      self.assertTrue(painter.begin(image))
      self.assertTrue(each.play(painter))
      painter.end()
      self.assertEqual(image, self.picture())

  def test_pages(self) -> None:
    """A PDF of two pages, with a name and a file inside."""
    one = QPdfWriter('h.pdf')
    one.setTitle('Two pages')
    self.assertEqual(one.title(), 'Two pages')
    one.setCreator('Hay')
    self.assertEqual(one.creator(), 'Hay')
    one.setAuthor('Ann')
    self.assertEqual(one.author(), 'Ann')
    number = QUuid('{12345678-1234-1234-1234-123456789abc}')
    one.setDocumentId(number)
    self.assertEqual(one.documentId(), number)
    one.setResolution(72)
    self.assertEqual(one.resolution(), 72)
    version = QPagedPaintDevice.PdfVersion.PdfVersion_1_6
    one.setPdfVersion(version)
    self.assertEqual(one.pdfVersion(), version)
    self.assertTrue(one.setPageSize(QPageSize(QPageSize.PageSizeId.A6)))
    one.addFileAttachment('in.txt', b'inside', 'text/plain')
    painter = QPainter(one)
    painter.drawLine(QPointF(0.0, 0.0), QPointF(50.0, 50.0))
    self.assertTrue(one.newPage())
    painter.drawRect(QRect(1, 2, 30, 40))
    self.assertTrue(painter.end())
    data = self.read('h.pdf')
    self.assertTrue(data.startswith(b'%PDF-1.6'))
    self.assertEqual(len(re.findall(rb'/Type\s*/Page\b', data)), 2)
    self.assertIn(b'/EmbeddedFile', data)
    box = re.search(rb'/MediaBox \[([\d. ]+)\]', data).group(1).split()
    self.assertEqual([round(float(each)) for each in box], [0, 0, 297, 420])

  def test_pages_into_memory(self) -> None:
    """The same to a device."""
    device = QBuffer()
    self.assertTrue(device.open(QIODevice.OpenModeFlag.WriteOnly))
    one = QPdfWriter(device)
    painter = QPainter(one)
    painter.drawPoint(1, 1)
    painter.end()
    self.assertTrue(bytes(device.data()).startswith(b'%PDF-'))
