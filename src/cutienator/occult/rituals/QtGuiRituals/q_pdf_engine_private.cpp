//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Edited by hand on
//  2026-11-25: added by hand: 'ritual_ZN17QPdfEnginePrivate7xprintfEPKcz'.
//  Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_PDF)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpdf_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtGui/qtransform.h>
#include <QtCore/qpoint.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearrayview.h>
#include <cstring>

//  A QPdfEnginePrivate that Python can take functions over in. Every QPdfEnginePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQPdfEnginePrivateCall0)(const void *, int *);
typedef void * (*CuteQPdfEnginePrivateCall1)(const void *, int *);
typedef void * (*CuteQPdfEnginePrivateCall2)(const void *, int *);
class CuteQPdfEnginePrivate : public QPdfEnginePrivate {
public:
  using QPdfEnginePrivate::QPdfEnginePrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QPaintEnginePrivate18systemStateChangedEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPaintEnginePrivate15aggregateEngineEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QPaintEnginePrivate12nativeHandleEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QPaintEnginePrivate::systemStateChanged()
  void systemStateChanged() override {
    if (taken[0]) {
      int handled = 0;
      CuteQPdfEnginePrivateCall0 call = reinterpret_cast<CuteQPdfEnginePrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QPaintEnginePrivate::systemStateChanged();
  }

  //  QPaintEngine *QPaintEnginePrivate::aggregateEngine()
  QPaintEngine *aggregateEngine() override {
    if (taken[1]) {
      int handled = 0;
      CuteQPdfEnginePrivateCall1 call = reinterpret_cast<CuteQPdfEnginePrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPaintEngine *>(given);
    }
    return QPaintEnginePrivate::aggregateEngine();
  }

  //  Qt::HANDLE QPaintEnginePrivate::nativeHandle()
  Qt::HANDLE nativeHandle() override {
    if (taken[2]) {
      int handled = 0;
      CuteQPdfEnginePrivateCall2 call = reinterpret_cast<CuteQPdfEnginePrivateCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<Qt::HANDLE>(given);
    }
    return QPaintEnginePrivate::nativeHandle();
  }
};

//  QPdfEngine *QPdfEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
QPdfEngine *ritual_ZN17QPdfEnginePrivate6q_funcEv(QPdfEnginePrivate *self) {
  return self->q_func();
}

//  const QPdfEngine *QPdfEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPdfEngine *ritual_ZNK17QPdfEnginePrivate6q_funcEv(
    const QPdfEnginePrivate *self) {
  return self->q_func();
}

//  QPdfEnginePrivate::QPdfEnginePrivate()
extern "C" Q_DECL_EXPORT
QPdfEnginePrivate *ritual_ZN17QPdfEnginePrivateC1Ev() {
  return new CuteQPdfEnginePrivate();
}

//  QPdfEnginePrivate::~QPdfEnginePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivateD1Ev(QPdfEnginePrivate *self) {
  delete self;
}

//  uint QPdfEnginePrivate::requestObject()
extern "C" Q_DECL_EXPORT
uint ritual_ZN17QPdfEnginePrivate13requestObjectEv(QPdfEnginePrivate *self) {
  return self->requestObject();
}

//  void QPdfEnginePrivate::writeHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate11writeHeaderEv(QPdfEnginePrivate *self) {
  self->writeHeader();
}

//  void QPdfEnginePrivate::writeTail()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate9writeTailEv(QPdfEnginePrivate *self) {
  self->writeTail();
}

//  int QPdfEnginePrivate::addImage(const QImage &image, bool *bitmap, bool
//      lossless, qint64 serial_no)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate8addImageERK6QImagePbbx(
    QPdfEnginePrivate *self,
    const QImage *image,
    bool *bitmap,
    bool lossless,
    qint64 serial_no) {
  return self->addImage(*image, bitmap, lossless, serial_no);
}

//  int QPdfEnginePrivate::addConstantAlphaObject(int brushAlpha, int
//      penAlpha)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate22addConstantAlphaObjectEii(
    QPdfEnginePrivate *self,
    int brushAlpha,
    int penAlpha) {
  return self->addConstantAlphaObject(brushAlpha, penAlpha);
}

//  int QPdfEnginePrivate::addBrushPattern(const QTransform &matrix, bool
//      *specifyColor, int *gStateObject)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate15addBrushPatternERK10QTransformPbPi(
    QPdfEnginePrivate *self,
    const QTransform *matrix,
    bool *specifyColor,
    int *gStateObject) {
  return self->addBrushPattern(*matrix, specifyColor, gStateObject);
}

//  void QPdfEnginePrivate::drawTextItem(const QPointF &p, const QTextItemInt
//      &ti)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate12drawTextItemERK7QPointFRK12QTextItemInt(
    QPdfEnginePrivate *self,
    const QPointF *p,
    const QTextItemInt *ti) {
  self->drawTextItem(*p, *ti);
}

//  QTransform QPdfEnginePrivate::pageMatrix() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK17QPdfEnginePrivate10pageMatrixEv(
    const QPdfEnginePrivate *self) {
  return new QTransform(self->pageMatrix());
}

//  void QPdfEnginePrivate::newPage()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate7newPageEv(QPdfEnginePrivate *self) {
  self->newPage();
}

//  int QPdfEnginePrivate::gradientBrush(const QBrush &b, const QTransform
//      &matrix, int *gStateObject)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate13gradientBrushERK6QBrushRK10QTransformPi(
    QPdfEnginePrivate *self,
    const QBrush *b,
    const QTransform *matrix,
    int *gStateObject) {
  return self->gradientBrush(*b, *matrix, gStateObject);
}

//  int QPdfEnginePrivate::generateGradientShader(const QGradient *gradient,
//      const QTransform &matrix, bool alpha)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate22generateGradientShaderEPK9QGradientRK10QTransformb(
    QPdfEnginePrivate *self,
    const QGradient *gradient,
    const QTransform *matrix,
    bool alpha) {
  return self->generateGradientShader(gradient, *matrix, alpha);
}

//  int QPdfEnginePrivate::generateLinearGradientShader(const QLinearGradient
//      *lg, const QTransform &matrix, bool alpha)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate28generateLinearGradientShaderEPK15QLinearGradientRK10QTransformb(
    QPdfEnginePrivate *self,
    const QLinearGradient *lg,
    const QTransform *matrix,
    bool alpha) {
  return self->generateLinearGradientShader(lg, *matrix, alpha);
}

//  int QPdfEnginePrivate::generateRadialGradientShader(const QRadialGradient
//      *gradient, const QTransform &matrix, bool alpha)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate28generateRadialGradientShaderEPK15QRadialGradientRK10QTransformb(
    QPdfEnginePrivate *self,
    const QRadialGradient *gradient,
    const QTransform *matrix,
    bool alpha) {
  return self->generateRadialGradientShader(gradient, *matrix, alpha);
}

//  ShadingFunctionResult QPdfEnginePrivate::createShadingFunction(const
//      QGradient *gradient, int from, int to, bool reflect, bool alpha)
extern "C" Q_DECL_EXPORT
QPdfEnginePrivate::ShadingFunctionResult *ritual_ZN17QPdfEnginePrivate21createShadingFunctionEPK9QGradientiibb(
    QPdfEnginePrivate *self,
    const QGradient *gradient,
    int from,
    int to,
    bool reflect,
    bool alpha) {
  return new QPdfEnginePrivate::ShadingFunctionResult(
      self->createShadingFunction(
          gradient,
          from,
          to,
          reflect,
          alpha));
}

//  QPdfEngine::ColorModel QPdfEnginePrivate::colorModelForColor(const QColor
//      &color) const
extern "C" Q_DECL_EXPORT
QPdfEngine::ColorModel ritual_ZNK17QPdfEnginePrivate18colorModelForColorERK6QColor(
    const QPdfEnginePrivate *self,
    const QColor *color) {
  return self->colorModelForColor(*color);
}

//  void QPdfEnginePrivate::writeColor(ColorDomain domain, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate10writeColorENS_11ColorDomainERK6QColor(
    QPdfEnginePrivate *self,
    QPdfEnginePrivate::ColorDomain domain,
    const QColor *color) {
  self->writeColor(domain, *color);
}

//  void QPdfEnginePrivate::writeInfo(const QDateTime &date)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate9writeInfoERK9QDateTime(
    QPdfEnginePrivate *self,
    const QDateTime *date) {
  self->writeInfo(*date);
}

//  int QPdfEnginePrivate::writeXmpDocumentMetaData(const QDateTime &date)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate24writeXmpDocumentMetaDataERK9QDateTime(
    QPdfEnginePrivate *self,
    const QDateTime *date) {
  return self->writeXmpDocumentMetaData(*date);
}

//  int QPdfEnginePrivate::writeOutputIntent()
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate17writeOutputIntentEv(
    QPdfEnginePrivate *self) {
  return self->writeOutputIntent();
}

//  void QPdfEnginePrivate::writePageRoot()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate13writePageRootEv(QPdfEnginePrivate *self) {
  self->writePageRoot();
}

//  void QPdfEnginePrivate::writeDestsRoot()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate14writeDestsRootEv(
    QPdfEnginePrivate *self) {
  self->writeDestsRoot();
}

//  void QPdfEnginePrivate::writeAttachmentRoot()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate19writeAttachmentRootEv(
    QPdfEnginePrivate *self) {
  self->writeAttachmentRoot();
}

//  void QPdfEnginePrivate::writeNamesRoot()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate14writeNamesRootEv(
    QPdfEnginePrivate *self) {
  self->writeNamesRoot();
}

//  void QPdfEnginePrivate::writeFonts()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate10writeFontsEv(QPdfEnginePrivate *self) {
  self->writeFonts();
}

//  void QPdfEnginePrivate::embedFont(QFontSubset *font)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate9embedFontEP11QFontSubset(
    QPdfEnginePrivate *self,
    QFontSubset *font) {
  self->embedFont(font);
}

//  qreal QPdfEnginePrivate::calcUserUnit() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QPdfEnginePrivate12calcUserUnitEv(
    const QPdfEnginePrivate *self) {
  return self->calcUserUnit();
}

//  int QPdfEnginePrivate::writeImage(const QByteArray &data, int width, int
//      height, WriteImageOption option, int maskObject, int softMaskObject,
//      bool dct, bool isMono)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate10writeImageERK10QByteArrayiiNS_16WriteImageOptionEiibb(
    QPdfEnginePrivate *self,
    const QByteArray *data,
    int width,
    int height,
    QPdfEnginePrivate::WriteImageOption option,
    int maskObject,
    int softMaskObject,
    bool dct,
    bool isMono) {
  return self->writeImage(
      *data,
      width,
      height,
      option,
      maskObject,
      softMaskObject,
      dct,
      isMono);
}

//  void QPdfEnginePrivate::writePage()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate9writePageEv(QPdfEnginePrivate *self) {
  self->writePage();
}

//  int QPdfEnginePrivate::addXrefEntry(int object, bool printostr)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate12addXrefEntryEib(
    QPdfEnginePrivate *self,
    int object,
    bool printostr) {
  return self->addXrefEntry(object, printostr);
}

//  void QPdfEnginePrivate::printString(QStringView string)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate11printStringE11QStringView(
    QPdfEnginePrivate *self,
    const QString *string) {
  self->printString(QStringView(*string));
}

//  void QPdfEnginePrivate::write(QByteArrayView data)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate5writeE14QByteArrayView(
    QPdfEnginePrivate *self,
    const QByteArrayView *data) {
  self->write(*data);
}

//  int QPdfEnginePrivate::writeCompressed(const char *src, int len)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate15writeCompressedEPKci(
    QPdfEnginePrivate *self,
    const char *src,
    int len) {
  return self->writeCompressed(src, len);
}

//  int QPdfEnginePrivate::writeCompressed(const QByteArray &data)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate15writeCompressedERK10QByteArray(
    QPdfEnginePrivate *self,
    const QByteArray *data) {
  return self->writeCompressed(*data);
}

//  int QPdfEnginePrivate::writeCompressed(QIODevice *dev)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QPdfEnginePrivate15writeCompressedEP9QIODevice(
    QPdfEnginePrivate *self,
    QIODevice *dev) {
  return self->writeCompressed(dev);
}

//  a Python function taken by a CuteQPdfEnginePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPdfEnginePrivate(
    QPdfEnginePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPdfEnginePrivate *>(self)->take(key, call);
}

//  a QPdfEnginePrivate::ShadingFunctionResult a ritual of QPdfEnginePrivate
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPdfEnginePrivate__QPdfEnginePrivate_ShadingFunctionResult(
    QPdfEnginePrivate::ShadingFunctionResult *self) {
  delete self;
}

//  void QPdfEnginePrivate::xprintf(const char *fmt, ...)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPdfEnginePrivate7xprintfEPKcz(
    QPdfEnginePrivate *self,
    const char *text) {
  self->xprintf("%s", text);
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_PDF)
#include <QtGui/qpen.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/quuid.h>
#include <QtGui/qpdfoutputintent.h>
#include <QtGui/qpagelayout.h>
#include <QtCore/qlist.h>

//  reads the data member int QPdfEnginePrivate::currentObject
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate13currentObject(QPdfEnginePrivate *self) {
  return self->currentObject;
}

//  writes the data member int QPdfEnginePrivate::currentObject
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate13currentObject(
    QPdfEnginePrivate *self,
    int value) {
  self->currentObject = value;
}

//  reads the data member QPdfPage * QPdfEnginePrivate::currentPage
extern "C" Q_DECL_EXPORT
QPdfPage *ritual_get_17QPdfEnginePrivate11currentPage(
    QPdfEnginePrivate *self) {
  return self->currentPage;
}

//  writes the data member QPdfPage * QPdfEnginePrivate::currentPage
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate11currentPage(
    QPdfEnginePrivate *self,
    QPdfPage *value) {
  self->currentPage = value;
}

//  reads the data member QPointF QPdfEnginePrivate::brushOrigin
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_17QPdfEnginePrivate11brushOrigin(
    QPdfEnginePrivate *self) {
  return &self->brushOrigin;
}

//  writes the data member QPointF QPdfEnginePrivate::brushOrigin
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate11brushOrigin(
    QPdfEnginePrivate *self,
    const QPointF *value) {
  self->brushOrigin = *value;
}

//  reads the data member QBrush QPdfEnginePrivate::brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_17QPdfEnginePrivate5brush(QPdfEnginePrivate *self) {
  return &self->brush;
}

//  writes the data member QBrush QPdfEnginePrivate::brush
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate5brush(
    QPdfEnginePrivate *self,
    const QBrush *value) {
  self->brush = *value;
}

//  reads the data member QPen QPdfEnginePrivate::pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_17QPdfEnginePrivate3pen(QPdfEnginePrivate *self) {
  return &self->pen;
}

//  writes the data member QPen QPdfEnginePrivate::pen
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate3pen(
    QPdfEnginePrivate *self,
    const QPen *value) {
  self->pen = *value;
}

//  reads the data member QList<QPainterPath> QPdfEnginePrivate::clips
extern "C" Q_DECL_EXPORT
QList<QPainterPath> *ritual_get_17QPdfEnginePrivate5clips(
    QPdfEnginePrivate *self) {
  return &self->clips;
}

//  writes the data member QList<QPainterPath> QPdfEnginePrivate::clips
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate5clips(
    QPdfEnginePrivate *self,
    const QList<QPainterPath> *value) {
  self->clips = *value;
}

//  reads the data member bool QPdfEnginePrivate::clipEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_17QPdfEnginePrivate11clipEnabled(QPdfEnginePrivate *self) {
  return self->clipEnabled;
}

//  writes the data member bool QPdfEnginePrivate::clipEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate11clipEnabled(
    QPdfEnginePrivate *self,
    bool value) {
  self->clipEnabled = value;
}

//  reads the data member bool QPdfEnginePrivate::allClipped
extern "C" Q_DECL_EXPORT
bool ritual_get_17QPdfEnginePrivate10allClipped(QPdfEnginePrivate *self) {
  return self->allClipped;
}

//  writes the data member bool QPdfEnginePrivate::allClipped
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate10allClipped(
    QPdfEnginePrivate *self,
    bool value) {
  self->allClipped = value;
}

//  reads the data member bool QPdfEnginePrivate::hasPen
extern "C" Q_DECL_EXPORT
bool ritual_get_17QPdfEnginePrivate6hasPen(QPdfEnginePrivate *self) {
  return self->hasPen;
}

//  writes the data member bool QPdfEnginePrivate::hasPen
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate6hasPen(
    QPdfEnginePrivate *self,
    bool value) {
  self->hasPen = value;
}

//  reads the data member bool QPdfEnginePrivate::hasBrush
extern "C" Q_DECL_EXPORT
bool ritual_get_17QPdfEnginePrivate8hasBrush(QPdfEnginePrivate *self) {
  return self->hasBrush;
}

//  writes the data member bool QPdfEnginePrivate::hasBrush
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate8hasBrush(
    QPdfEnginePrivate *self,
    bool value) {
  self->hasBrush = value;
}

//  reads the data member bool QPdfEnginePrivate::simplePen
extern "C" Q_DECL_EXPORT
bool ritual_get_17QPdfEnginePrivate9simplePen(QPdfEnginePrivate *self) {
  return self->simplePen;
}

//  writes the data member bool QPdfEnginePrivate::simplePen
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate9simplePen(
    QPdfEnginePrivate *self,
    bool value) {
  self->simplePen = value;
}

//  reads the data member bool QPdfEnginePrivate::needsTransform
extern "C" Q_DECL_EXPORT
bool ritual_get_17QPdfEnginePrivate14needsTransform(
    QPdfEnginePrivate *self) {
  return self->needsTransform;
}

//  writes the data member bool QPdfEnginePrivate::needsTransform
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate14needsTransform(
    QPdfEnginePrivate *self,
    bool value) {
  self->needsTransform = value;
}

//  reads the data member qreal QPdfEnginePrivate::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QPdfEnginePrivate7opacity(QPdfEnginePrivate *self) {
  return self->opacity;
}

//  writes the data member qreal QPdfEnginePrivate::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate7opacity(
    QPdfEnginePrivate *self,
    qreal value) {
  self->opacity = value;
}

//  reads the data member QPdfEngine::PdfVersion
//      QPdfEnginePrivate::pdfVersion
extern "C" Q_DECL_EXPORT
QPdfEngine::PdfVersion ritual_get_17QPdfEnginePrivate10pdfVersion(
    QPdfEnginePrivate *self) {
  return self->pdfVersion;
}

//  writes the data member QPdfEngine::PdfVersion
//      QPdfEnginePrivate::pdfVersion
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate10pdfVersion(
    QPdfEnginePrivate *self,
    QPdfEngine::PdfVersion value) {
  self->pdfVersion = value;
}

//  reads the data member QPdfEngine::ColorModel
//      QPdfEnginePrivate::colorModel
extern "C" Q_DECL_EXPORT
QPdfEngine::ColorModel ritual_get_17QPdfEnginePrivate10colorModel(
    QPdfEnginePrivate *self) {
  return self->colorModel;
}

//  writes the data member QPdfEngine::ColorModel
//      QPdfEnginePrivate::colorModel
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate10colorModel(
    QPdfEnginePrivate *self,
    QPdfEngine::ColorModel value) {
  self->colorModel = value;
}

//  reads the data member QPaintDevice * QPdfEnginePrivate::pdev
extern "C" Q_DECL_EXPORT
QPaintDevice *ritual_get_17QPdfEnginePrivate4pdev(QPdfEnginePrivate *self) {
  return self->pdev;
}

//  writes the data member QPaintDevice * QPdfEnginePrivate::pdev
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate4pdev(
    QPdfEnginePrivate *self,
    QPaintDevice *value) {
  self->pdev = value;
}

//  reads the data member QIODevice * QPdfEnginePrivate::outDevice
extern "C" Q_DECL_EXPORT
QIODevice *ritual_get_17QPdfEnginePrivate9outDevice(
    QPdfEnginePrivate *self) {
  return self->outDevice;
}

//  writes the data member QIODevice * QPdfEnginePrivate::outDevice
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate9outDevice(
    QPdfEnginePrivate *self,
    QIODevice *value) {
  self->outDevice = value;
}

//  reads the data member bool QPdfEnginePrivate::ownsDevice
extern "C" Q_DECL_EXPORT
bool ritual_get_17QPdfEnginePrivate10ownsDevice(QPdfEnginePrivate *self) {
  return self->ownsDevice;
}

//  writes the data member bool QPdfEnginePrivate::ownsDevice
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate10ownsDevice(
    QPdfEnginePrivate *self,
    bool value) {
  self->ownsDevice = value;
}

//  reads the data member QString QPdfEnginePrivate::outputFileName
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPdfEnginePrivate14outputFileName(
    QPdfEnginePrivate *self) {
  return new QString(self->outputFileName);
}

//  writes the data member QString QPdfEnginePrivate::outputFileName
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate14outputFileName(
    QPdfEnginePrivate *self,
    const QString *value) {
  self->outputFileName = *value;
}

//  reads the data member QString QPdfEnginePrivate::title
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPdfEnginePrivate5title(QPdfEnginePrivate *self) {
  return new QString(self->title);
}

//  writes the data member QString QPdfEnginePrivate::title
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate5title(
    QPdfEnginePrivate *self,
    const QString *value) {
  self->title = *value;
}

//  reads the data member QString QPdfEnginePrivate::creator
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPdfEnginePrivate7creator(QPdfEnginePrivate *self) {
  return new QString(self->creator);
}

//  writes the data member QString QPdfEnginePrivate::creator
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate7creator(
    QPdfEnginePrivate *self,
    const QString *value) {
  self->creator = *value;
}

//  reads the data member QString QPdfEnginePrivate::author
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPdfEnginePrivate6author(QPdfEnginePrivate *self) {
  return new QString(self->author);
}

//  writes the data member QString QPdfEnginePrivate::author
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate6author(
    QPdfEnginePrivate *self,
    const QString *value) {
  self->author = *value;
}

//  reads the data member QUuid QPdfEnginePrivate::documentId
extern "C" Q_DECL_EXPORT
QUuid *ritual_get_17QPdfEnginePrivate10documentId(QPdfEnginePrivate *self) {
  return &self->documentId;
}

//  writes the data member QUuid QPdfEnginePrivate::documentId
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate10documentId(
    QPdfEnginePrivate *self,
    const QUuid *value) {
  self->documentId = *value;
}

//  reads the data member bool QPdfEnginePrivate::embedFonts
extern "C" Q_DECL_EXPORT
bool ritual_get_17QPdfEnginePrivate10embedFonts(QPdfEnginePrivate *self) {
  return self->embedFonts;
}

//  writes the data member bool QPdfEnginePrivate::embedFonts
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate10embedFonts(
    QPdfEnginePrivate *self,
    bool value) {
  self->embedFonts = value;
}

//  reads the data member int QPdfEnginePrivate::resolution
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate10resolution(QPdfEnginePrivate *self) {
  return self->resolution;
}

//  writes the data member int QPdfEnginePrivate::resolution
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate10resolution(
    QPdfEnginePrivate *self,
    int value) {
  self->resolution = value;
}

//  reads the data member QPdfOutputIntent QPdfEnginePrivate::outputIntent
extern "C" Q_DECL_EXPORT
QPdfOutputIntent *ritual_get_17QPdfEnginePrivate12outputIntent(
    QPdfEnginePrivate *self) {
  return &self->outputIntent;
}

//  writes the data member QPdfOutputIntent QPdfEnginePrivate::outputIntent
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate12outputIntent(
    QPdfEnginePrivate *self,
    const QPdfOutputIntent *value) {
  self->outputIntent = *value;
}

//  reads the data member QPageLayout QPdfEnginePrivate::m_pageLayout
extern "C" Q_DECL_EXPORT
QPageLayout *ritual_get_17QPdfEnginePrivate12m_pageLayout(
    QPdfEnginePrivate *self) {
  return &self->m_pageLayout;
}

//  writes the data member QPageLayout QPdfEnginePrivate::m_pageLayout
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate12m_pageLayout(
    QPdfEnginePrivate *self,
    const QPageLayout *value) {
  self->m_pageLayout = *value;
}

//  reads the data member QList<int> QPdfEnginePrivate::xrefPositions
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_17QPdfEnginePrivate13xrefPositions(
    QPdfEnginePrivate *self) {
  return &self->xrefPositions;
}

//  writes the data member QList<int> QPdfEnginePrivate::xrefPositions
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate13xrefPositions(
    QPdfEnginePrivate *self,
    const QList<int> *value) {
  self->xrefPositions = *value;
}

//  reads the data member QDataStream * QPdfEnginePrivate::stream
extern "C" Q_DECL_EXPORT
QDataStream *ritual_get_17QPdfEnginePrivate6stream(QPdfEnginePrivate *self) {
  return self->stream;
}

//  writes the data member QDataStream * QPdfEnginePrivate::stream
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate6stream(
    QPdfEnginePrivate *self,
    QDataStream *value) {
  self->stream = value;
}

//  reads the data member int QPdfEnginePrivate::streampos
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate9streampos(QPdfEnginePrivate *self) {
  return self->streampos;
}

//  writes the data member int QPdfEnginePrivate::streampos
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate9streampos(
    QPdfEnginePrivate *self,
    int value) {
  self->streampos = value;
}

//  reads the data member int QPdfEnginePrivate::pageRoot
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate8pageRoot(QPdfEnginePrivate *self) {
  return self->pageRoot;
}

//  writes the data member int QPdfEnginePrivate::pageRoot
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate8pageRoot(
    QPdfEnginePrivate *self,
    int value) {
  self->pageRoot = value;
}

//  reads the data member int QPdfEnginePrivate::namesRoot
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate9namesRoot(QPdfEnginePrivate *self) {
  return self->namesRoot;
}

//  writes the data member int QPdfEnginePrivate::namesRoot
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate9namesRoot(
    QPdfEnginePrivate *self,
    int value) {
  self->namesRoot = value;
}

//  reads the data member int QPdfEnginePrivate::destsRoot
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate9destsRoot(QPdfEnginePrivate *self) {
  return self->destsRoot;
}

//  writes the data member int QPdfEnginePrivate::destsRoot
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate9destsRoot(
    QPdfEnginePrivate *self,
    int value) {
  self->destsRoot = value;
}

//  reads the data member int QPdfEnginePrivate::attachmentsRoot
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate15attachmentsRoot(
    QPdfEnginePrivate *self) {
  return self->attachmentsRoot;
}

//  writes the data member int QPdfEnginePrivate::attachmentsRoot
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate15attachmentsRoot(
    QPdfEnginePrivate *self,
    int value) {
  self->attachmentsRoot = value;
}

//  reads the data member int QPdfEnginePrivate::catalog
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate7catalog(QPdfEnginePrivate *self) {
  return self->catalog;
}

//  writes the data member int QPdfEnginePrivate::catalog
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate7catalog(
    QPdfEnginePrivate *self,
    int value) {
  self->catalog = value;
}

//  reads the data member int QPdfEnginePrivate::info
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate4info(QPdfEnginePrivate *self) {
  return self->info;
}

//  writes the data member int QPdfEnginePrivate::info
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate4info(
    QPdfEnginePrivate *self,
    int value) {
  self->info = value;
}

//  reads the data member int QPdfEnginePrivate::graphicsState
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate13graphicsState(QPdfEnginePrivate *self) {
  return self->graphicsState;
}

//  writes the data member int QPdfEnginePrivate::graphicsState
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate13graphicsState(
    QPdfEnginePrivate *self,
    int value) {
  self->graphicsState = value;
}

//  reads the data member int QPdfEnginePrivate::patternColorSpaceRGB
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate20patternColorSpaceRGB(
    QPdfEnginePrivate *self) {
  return self->patternColorSpaceRGB;
}

//  writes the data member int QPdfEnginePrivate::patternColorSpaceRGB
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate20patternColorSpaceRGB(
    QPdfEnginePrivate *self,
    int value) {
  self->patternColorSpaceRGB = value;
}

//  reads the data member int QPdfEnginePrivate::patternColorSpaceGrayscale
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate26patternColorSpaceGrayscale(
    QPdfEnginePrivate *self) {
  return self->patternColorSpaceGrayscale;
}

//  writes the data member int QPdfEnginePrivate::patternColorSpaceGrayscale
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate26patternColorSpaceGrayscale(
    QPdfEnginePrivate *self,
    int value) {
  self->patternColorSpaceGrayscale = value;
}

//  reads the data member int QPdfEnginePrivate::patternColorSpaceCMYK
extern "C" Q_DECL_EXPORT
int ritual_get_17QPdfEnginePrivate21patternColorSpaceCMYK(
    QPdfEnginePrivate *self) {
  return self->patternColorSpaceCMYK;
}

//  writes the data member int QPdfEnginePrivate::patternColorSpaceCMYK
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate21patternColorSpaceCMYK(
    QPdfEnginePrivate *self,
    int value) {
  self->patternColorSpaceCMYK = value;
}

//  reads the data member QList<uint> QPdfEnginePrivate::pages
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_17QPdfEnginePrivate5pages(
    QPdfEnginePrivate *self) {
  return &self->pages;
}

//  writes the data member QList<uint> QPdfEnginePrivate::pages
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate5pages(
    QPdfEnginePrivate *self,
    const QList<unsigned int> *value) {
  self->pages = *value;
}

//  reads the data member QByteArray QPdfEnginePrivate::xmpDocumentMetadata
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_17QPdfEnginePrivate19xmpDocumentMetadata(
    QPdfEnginePrivate *self) {
  return &self->xmpDocumentMetadata;
}

//  writes the data member QByteArray QPdfEnginePrivate::xmpDocumentMetadata
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate19xmpDocumentMetadata(
    QPdfEnginePrivate *self,
    const QByteArray *value) {
  self->xmpDocumentMetadata = *value;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/private/qfontengine_p.h>
#include <QtGui/private/qfontsubset_p.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if !defined(QT_NO_PDF)

//  reads the data member QHash<QFontEngine::FaceId, QFontSubset *>
//      QPdfEnginePrivate::fonts
extern "C" Q_DECL_EXPORT
QHash<QFontEngine::FaceId, QFontSubset *> *ritual_get_17QPdfEnginePrivate5fonts(
    QPdfEnginePrivate *self) {
  return &self->fonts;
}

//  writes the data member QHash<QFontEngine::FaceId, QFontSubset *>
//      QPdfEnginePrivate::fonts
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate5fonts(
    QPdfEnginePrivate *self,
    const QHash<QFontEngine::FaceId, QFontSubset *> *value) {
  self->fonts = *value;
}

//  reads the data member QList<DestInfo> QPdfEnginePrivate::destCache
extern "C" Q_DECL_EXPORT
QList<QPdfEnginePrivate::DestInfo> *ritual_get_17QPdfEnginePrivate9destCache(
    QPdfEnginePrivate *self) {
  return &self->destCache;
}

//  writes the data member QList<DestInfo> QPdfEnginePrivate::destCache
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate9destCache(
    QPdfEnginePrivate *self,
    const QList<QPdfEnginePrivate::DestInfo> *value) {
  self->destCache = *value;
}

//  reads the data member QList<AttachmentInfo> QPdfEnginePrivate::fileCache
extern "C" Q_DECL_EXPORT
QList<QPdfEnginePrivate::AttachmentInfo> *ritual_get_17QPdfEnginePrivate9fileCache(
    QPdfEnginePrivate *self) {
  return &self->fileCache;
}

//  writes the data member QList<AttachmentInfo> QPdfEnginePrivate::fileCache
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate9fileCache(
    QPdfEnginePrivate *self,
    const QList<QPdfEnginePrivate::AttachmentInfo> *value) {
  self->fileCache = *value;
}

#endif  // !defined(QT_NO_PDF)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_PDF)

//  the QMetaType of QPdfEnginePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QPdfEnginePrivate>());
}

#endif  // !defined(QT_NO_PDF)
