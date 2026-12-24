//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qimagecapture.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQImageCapture', 'CutePlacedQImageCapture',
//  'ritual_cute_placed_size_QImageCapture',
//  'ritual_cute_place_QImageCapture', written by hand on 2026-12-24, and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtMultimedia/qimagecapture.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtMultimedia/qmediametadata.h>
#include <QtGui/qimage.h>
#include <QtMultimedia/qvideoframe.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>
#include <QtMultimedia/QImageCapture>

//  A QImageCapture that Python can take functions over in. Every QImageCapture
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQImageCaptureCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQImageCaptureCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQImageCaptureCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQImageCaptureCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQImageCaptureCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQImageCaptureCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQImageCaptureCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQImageCapture : public QImageCapture {
public:
  using QImageCapture::QImageCapture;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQImageCaptureCall0 call = reinterpret_cast<CuteQImageCaptureCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQImageCaptureCall1 call = reinterpret_cast<CuteQImageCaptureCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQImageCaptureCall2 call = reinterpret_cast<CuteQImageCaptureCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQImageCaptureCall3 call = reinterpret_cast<CuteQImageCaptureCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQImageCaptureCall4 call = reinterpret_cast<CuteQImageCaptureCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQImageCaptureCall5 call = reinterpret_cast<CuteQImageCaptureCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQImageCaptureCall6 call = reinterpret_cast<CuteQImageCaptureCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QImageCapture::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QImageCapture::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QImageCapture::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QImageCapture10metaObjectEv(
    const QImageCapture *self) {
  return self->metaObject();
}

//  void *QImageCapture::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QImageCapture11qt_metacastEPKc(
    QImageCapture *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QImageCapture::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QImageCapture11qt_metacallEN11QMetaObject4CallEiPPv(
    QImageCapture *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QImageCapture::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QImageCapture2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QImageCapture::tr(s, c, n));
}

//  QImageCapture::QImageCapture(QObject *parent)
extern "C" Q_DECL_EXPORT
QImageCapture *ritual_ZN13QImageCaptureC1EP7QObject(QObject *parent) {
  return new CuteQImageCapture(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQImageCapture final : public CuteQImageCapture {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQImageCapture(CuteEnd end)
      : CuteQImageCapture(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQImageCapture() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QImageCapture(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQImageCapture));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QImageCapture *ritual_cute_place_QImageCapture(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQImageCapture(
      reinterpret_cast<CutePlacedQImageCapture::CuteEnd>(end));
}

//  QImageCapture::~QImageCapture()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCaptureD1Ev(QImageCapture *self) {
  delete self;
}

//  bool QImageCapture::isAvailable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QImageCapture11isAvailableEv(const QImageCapture *self) {
  return self->isAvailable();
}

//  QMediaCaptureSession *QImageCapture::captureSession() const
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_ZNK13QImageCapture14captureSessionEv(
    const QImageCapture *self) {
  return self->captureSession();
}

//  Error QImageCapture::error() const
extern "C" Q_DECL_EXPORT
QImageCapture::Error ritual_ZNK13QImageCapture5errorEv(
    const QImageCapture *self) {
  return self->error();
}

//  QString QImageCapture::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QImageCapture11errorStringEv(
    const QImageCapture *self) {
  return new QString(self->errorString());
}

//  bool QImageCapture::isReadyForCapture() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QImageCapture17isReadyForCaptureEv(
    const QImageCapture *self) {
  return self->isReadyForCapture();
}

//  FileFormat QImageCapture::fileFormat() const
extern "C" Q_DECL_EXPORT
QImageCapture::FileFormat ritual_ZNK13QImageCapture10fileFormatEv(
    const QImageCapture *self) {
  return self->fileFormat();
}

//  void QImageCapture::setFileFormat(FileFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture13setFileFormatENS_10FileFormatE(
    QImageCapture *self,
    QImageCapture::FileFormat format) {
  self->setFileFormat(format);
}

//  QList<FileFormat> QImageCapture::supportedFormats()
extern "C" Q_DECL_EXPORT
QList<QImageCapture::FileFormat> *ritual_ZN13QImageCapture16supportedFormatsEv() {
  return new QList<QImageCapture::FileFormat>(
      QImageCapture::supportedFormats());
}

//  QString QImageCapture::fileFormatName(FileFormat c)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QImageCapture14fileFormatNameENS_10FileFormatE(
    QImageCapture::FileFormat c) {
  return new QString(QImageCapture::fileFormatName(c));
}

//  QString QImageCapture::fileFormatDescription(FileFormat c)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QImageCapture21fileFormatDescriptionENS_10FileFormatE(
    QImageCapture::FileFormat c) {
  return new QString(QImageCapture::fileFormatDescription(c));
}

//  QSize QImageCapture::resolution() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QImageCapture10resolutionEv(const QImageCapture *self) {
  return new QSize(self->resolution());
}

//  void QImageCapture::setResolution(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture13setResolutionERK5QSize(
    QImageCapture *self,
    const QSize *a0) {
  self->setResolution(*a0);
}

//  void QImageCapture::setResolution(int width, int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture13setResolutionEii(
    QImageCapture *self,
    int width,
    int height) {
  self->setResolution(width, height);
}

//  Quality QImageCapture::quality() const
extern "C" Q_DECL_EXPORT
QImageCapture::Quality ritual_ZNK13QImageCapture7qualityEv(
    const QImageCapture *self) {
  return self->quality();
}

//  void QImageCapture::setQuality(Quality quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture10setQualityENS_7QualityE(
    QImageCapture *self,
    QImageCapture::Quality quality) {
  self->setQuality(quality);
}

//  QMediaMetaData QImageCapture::metaData() const
extern "C" Q_DECL_EXPORT
QMediaMetaData *ritual_ZNK13QImageCapture8metaDataEv(
    const QImageCapture *self) {
  return new QMediaMetaData(self->metaData());
}

//  void QImageCapture::setMetaData(const QMediaMetaData &metaData)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture11setMetaDataERK14QMediaMetaData(
    QImageCapture *self,
    const QMediaMetaData *metaData) {
  self->setMetaData(*metaData);
}

//  void QImageCapture::addMetaData(const QMediaMetaData &metaData)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture11addMetaDataERK14QMediaMetaData(
    QImageCapture *self,
    const QMediaMetaData *metaData) {
  self->addMetaData(*metaData);
}

//  int QImageCapture::captureToFile(const QString &location)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QImageCapture13captureToFileERK7QString(
    QImageCapture *self,
    const QString *location) {
  return self->captureToFile(*location);
}

//  int QImageCapture::capture()
extern "C" Q_DECL_EXPORT
int ritual_ZN13QImageCapture7captureEv(QImageCapture *self) {
  return self->capture();
}

//  void QImageCapture::errorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture12errorChangedEv(QImageCapture *self) {
  self->errorChanged();
}

//  void QImageCapture::errorOccurred(int id, QImageCapture::Error error,
//      const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture13errorOccurredEiNS_5ErrorERK7QString(
    QImageCapture *self,
    int id,
    QImageCapture::Error error,
    const QString *errorString) {
  self->errorOccurred(id, error, *errorString);
}

//  void QImageCapture::readyForCaptureChanged(bool ready)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture22readyForCaptureChangedEb(
    QImageCapture *self,
    bool ready) {
  self->readyForCaptureChanged(ready);
}

//  void QImageCapture::metaDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture15metaDataChangedEv(QImageCapture *self) {
  self->metaDataChanged();
}

//  void QImageCapture::fileFormatChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture17fileFormatChangedEv(QImageCapture *self) {
  self->fileFormatChanged();
}

//  void QImageCapture::qualityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture14qualityChangedEv(QImageCapture *self) {
  self->qualityChanged();
}

//  void QImageCapture::resolutionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture17resolutionChangedEv(QImageCapture *self) {
  self->resolutionChanged();
}

//  void QImageCapture::imageExposed(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture12imageExposedEi(QImageCapture *self, int id) {
  self->imageExposed(id);
}

//  void QImageCapture::imageCaptured(int id, const QImage &preview)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture13imageCapturedEiRK6QImage(
    QImageCapture *self,
    int id,
    const QImage *preview) {
  self->imageCaptured(id, *preview);
}

//  void QImageCapture::imageMetadataAvailable(int id, const QMediaMetaData
//      &metaData)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture22imageMetadataAvailableEiRK14QMediaMetaData(
    QImageCapture *self,
    int id,
    const QMediaMetaData *metaData) {
  self->imageMetadataAvailable(id, *metaData);
}

//  void QImageCapture::imageAvailable(int id, const QVideoFrame &frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture14imageAvailableEiRK11QVideoFrame(
    QImageCapture *self,
    int id,
    const QVideoFrame *frame) {
  self->imageAvailable(id, *frame);
}

//  void QImageCapture::imageSaved(int id, const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QImageCapture10imageSavedEiRK7QString(
    QImageCapture *self,
    int id,
    const QString *fileName) {
  self->imageSaved(id, *fileName);
}





//  a Python function taken by a CuteQImageCapture, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QImageCapture(
    QImageCapture *self,
    const char *key,
    void *call) {
  return static_cast<CuteQImageCapture *>(self)->take(key, call);
}

//  the method list moc wrote for QImageCapture, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QImageCapture() {
  return &QImageCapture::staticMetaObject;
}

//  a QList<QImageCapture::FileFormat> a ritual of QImageCapture gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QImageCapture__QList_QImageCapture_FileFormat(
    QList<QImageCapture::FileFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.



//  QList<QImageCapture::FileFormat>::QList()
extern "C" Q_DECL_EXPORT
QList<QImageCapture::FileFormat> *ritual_list_make_QImageCapture__FileFormat() {
  return new QList<QImageCapture::FileFormat>();
}

//  void QList<QImageCapture::FileFormat>::append(const
//      QImageCapture::FileFormat &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QImageCapture__FileFormat(
    QList<QImageCapture::FileFormat> *self,
    QImageCapture::FileFormat element) {
  self->append(element);
}

//  qsizetype QList<QImageCapture::FileFormat>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QImageCapture__FileFormat(
    const QList<QImageCapture::FileFormat> *self) {
  return self->size();
}

//  const QImageCapture::FileFormat
//      &QList<QImageCapture::FileFormat>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QImageCapture::FileFormat ritual_list_at_QImageCapture__FileFormat(
    const QList<QImageCapture::FileFormat> *self,
    long long index) {
  return self->at(index);
}

//  QList<QImageCapture::FileFormat>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QImageCapture__FileFormat(
    QList<QImageCapture::FileFormat> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QImageCapture::FileFormat>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QImageCapture__FileFormat() {
  return new QMetaType(QMetaType::fromType<QList<QImageCapture::FileFormat>>());
}

//  the QMetaSequence of QList<QImageCapture::FileFormat>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QImageCapture__FileFormat() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QImageCapture::FileFormat>>());
}
