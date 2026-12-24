//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qvideosink.h, Qt 6.12.0. Edited by hand on 2026-12-14:
//  ritual_cute_video_sink_rhi and ritual_cute_video_sink_set_rhi added, for
//  QVideoSink.rhi and setRhi, which give and take a QRhi, an eldritch class.
//  And on 2026-12-15: ritual_cute_video_sink_platform, for
//  QVideoSink.platformVideoSink, which gives a QPlatformVideoSink, an
//  eldritch class. Kept as it is when RitualGenerator writes the file again.
//  Edited by hand on 2026-12-24 (the ledger's P288): 'CuteQVideoSink',
//  'CutePlacedQVideoSink', 'ritual_cute_placed_size_QVideoSink',
//  'ritual_cute_place_QVideoSink'.
#include <new>
#include <QtMultimedia/qvideosink.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtMultimedia/qvideoframe.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QVideoSink that Python can take functions over in. Every QVideoSink
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVideoSinkCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVideoSinkCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoSinkCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoSinkCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoSinkCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoSinkCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVideoSinkCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVideoSink : public QVideoSink {
public:
  using QVideoSink::QVideoSink;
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
      int cuteHandled = 0;
      CuteQVideoSinkCall0 cuteCall = reinterpret_cast<CuteQVideoSinkCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQVideoSinkCall1 cuteCall = reinterpret_cast<CuteQVideoSinkCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQVideoSinkCall2 cuteCall = reinterpret_cast<CuteQVideoSinkCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQVideoSinkCall3 cuteCall = reinterpret_cast<CuteQVideoSinkCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQVideoSinkCall4 cuteCall = reinterpret_cast<CuteQVideoSinkCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQVideoSinkCall5 cuteCall = reinterpret_cast<CuteQVideoSinkCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQVideoSinkCall6 cuteCall = reinterpret_cast<CuteQVideoSinkCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return QVideoSink::metaObject();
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
    return QVideoSink::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVideoSink::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QVideoSink10metaObjectEv(
    const QVideoSink *self) {
  return self->metaObject();
}

//  void *QVideoSink::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QVideoSink11qt_metacastEPKc(
    QVideoSink *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVideoSink::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QVideoSink11qt_metacallEN11QMetaObject4CallEiPPv(
    QVideoSink *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVideoSink::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QVideoSink2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVideoSink::tr(s, c, n));
}

//  QVideoSink::QVideoSink(QObject *parent)
extern "C" Q_DECL_EXPORT
QVideoSink *ritual_ZN10QVideoSinkC1EP7QObject(QObject *parent) {
  return new CuteQVideoSink(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQVideoSink final : public CuteQVideoSink {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQVideoSink(CuteEnd end)
      : CuteQVideoSink(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQVideoSink() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QVideoSink(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQVideoSink));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QVideoSink *ritual_cute_place_QVideoSink(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQVideoSink(
      reinterpret_cast<CutePlacedQVideoSink::CuteEnd>(end));
}

//  QVideoSink::~QVideoSink()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVideoSinkD1Ev(QVideoSink *self) {
  delete self;
}

//  QSize QVideoSink::videoSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK10QVideoSink9videoSizeEv(const QVideoSink *self) {
  return new QSize(self->videoSize());
}

//  QString QVideoSink::subtitleText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QVideoSink12subtitleTextEv(const QVideoSink *self) {
  return new QString(self->subtitleText());
}

//  void QVideoSink::setSubtitleText(const QString &subtitle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVideoSink15setSubtitleTextERK7QString(
    QVideoSink *self,
    const QString *subtitle) {
  self->setSubtitleText(*subtitle);
}

//  void QVideoSink::setVideoFrame(const QVideoFrame &frame)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVideoSink13setVideoFrameERK11QVideoFrame(
    QVideoSink *self,
    const QVideoFrame *frame) {
  self->setVideoFrame(*frame);
}

//  QVideoFrame QVideoSink::videoFrame() const
extern "C" Q_DECL_EXPORT
QVideoFrame *ritual_ZNK10QVideoSink10videoFrameEv(const QVideoSink *self) {
  return new QVideoFrame(self->videoFrame());
}

//  void QVideoSink::videoFrameChanged(const QVideoFrame &frame) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QVideoSink17videoFrameChangedERK11QVideoFrame(
    const QVideoSink *self,
    const QVideoFrame *frame) {
  self->videoFrameChanged(*frame);
}

//  void QVideoSink::subtitleTextChanged(const QString &subtitleText) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QVideoSink19subtitleTextChangedERK7QString(
    const QVideoSink *self,
    const QString *subtitleText) {
  self->subtitleTextChanged(*subtitleText);
}

//  void QVideoSink::videoSizeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QVideoSink16videoSizeChangedEv(QVideoSink *self) {
  self->videoSizeChanged();
}

//  a Python function taken by a CuteQVideoSink, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVideoSink(QVideoSink *self, const char *key, void *call) {
  return static_cast<CuteQVideoSink *>(self)->take(key, call);
}

//  the method list moc wrote for QVideoSink, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVideoSink() {
  return &QVideoSink::staticMetaObject;
}

//  QRhi *QVideoSink::rhi() const
//  Added by hand on 2026-12-14: QRhi is an eldritch class, which Qt hands
//  out here.
extern "C" Q_DECL_EXPORT
QRhi *ritual_cute_video_sink_rhi(const QVideoSink *self) {
  return self->rhi();
}

//  void QVideoSink::setRhi(QRhi *rhi)
//  Added by hand on 2026-12-14: QRhi is an eldritch class, which Qt takes
//  here.
extern "C" Q_DECL_EXPORT
void ritual_cute_video_sink_set_rhi(QVideoSink *self, QRhi *rhi) {
  self->setRhi(rhi);
}

//  QPlatformVideoSink *QVideoSink::platformVideoSink() const
//  Added by hand on 2026-12-15: QPlatformVideoSink is an eldritch class,
//  which Qt hands out here. Its header is not needed for its address.
extern "C" Q_DECL_EXPORT
QPlatformVideoSink *ritual_cute_video_sink_platform(const QVideoSink *self) {
  return self->platformVideoSink();
}
