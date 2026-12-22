//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/qquick3dtexturedata.h, Qt 6.12.0. Edited by hand on 2026-12-22:
//  ritual_cute_placed_size_QQuick3DTextureData and
//  ritual_cute_place_QQuick3DTextureData added, for a class of Python that
//  is a type of QML (the ledger's P197). Kept as they are when
//  RitualGenerator writes the file again.
#include <QtQml/qqml.h>
#include <QtQuick3D/qquick3dtexturedata.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuick3DTextureData may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DTextureData : QQuick3DTextureData {
  using QQuick3DTextureData::updateSpatialNode;
  using QQuick3DTextureData::markAllDirty;
};

//  A QQuick3DTextureData that Python can take functions over in. Every QQuick3DTextureData
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuick3DTextureDataCall0)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DTextureDataCall1)(const void *, int *);
typedef void (*CuteQQuick3DTextureDataCall2)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DTextureDataCall3)(const void *, int *);
typedef void (*CuteQQuick3DTextureDataCall4)(const void *, int *);
typedef void (*CuteQQuick3DTextureDataCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DTextureDataCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DTextureDataCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureDataCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureDataCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureDataCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureDataCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureDataCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DTextureData : public QQuick3DTextureData {
public:
  using QQuick3DTextureData::QQuick3DTextureData;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DTextureData::updateSpatialNode(QSSGRenderGraphObject
  //      *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall0 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, node, &cuteHandled);
      if (cuteHandled) return static_cast<QSSGRenderGraphObject *>(cuteGiven);
    }
    return QQuick3DTextureData::updateSpatialNode(node);
  }

  //  void QQuick3DTextureData::markAllDirty()
  void markAllDirty() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall1 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DTextureData::markAllDirty();
  }

  //  void QQuick3DObject::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall2 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall2>(taken[2]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall3 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall4 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall5 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall6 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall7 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall8 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall9 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall10 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall11 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall11>(taken[11]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureDataCall12 cuteCall = reinterpret_cast<CuteQQuick3DTextureDataCall12>(taken[12]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QQuick3DTextureData::metaObject();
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
    return QQuick3DTextureData::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DTextureData::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QQuick3DTextureData10metaObjectEv(
    const QQuick3DTextureData *self) {
  return self->metaObject();
}

//  void *QQuick3DTextureData::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QQuick3DTextureData11qt_metacastEPKc(
    QQuick3DTextureData *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DTextureData::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQuick3DTextureData11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DTextureData *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DTextureData::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QQuick3DTextureData2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DTextureData::tr(s, c, n));
}

//  QQuick3DTextureData::QQuick3DTextureData(QQuick3DObject *parent)
extern "C" Q_DECL_EXPORT
QQuick3DTextureData *ritual_ZN19QQuick3DTextureDataC1EP14QQuick3DObject(
    QQuick3DObject *parent) {
  return new CuteQQuick3DTextureData(parent);
}

//  By hand on 2026-12-22 (the ledger's P197): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that is
//  a type of QML. It is to QML what Qt's own 'QQmlPrivate::QQmlElement' is:
//  as it goes, QML lets go of it first, by the function 'end' a ritual of
//  QtQml hands over, and its memory is given back without its size, as QML
//  keeps more behind it.
class CutePlacedQQuick3DTextureData final
    : public CuteQQuick3DTextureData {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQQuick3DTextureData(CuteEnd end)
      : CuteQQuick3DTextureData(nullptr), cuteEnd(end) {}
  ~CutePlacedQQuick3DTextureData() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. How many bytes into it its
//  QQmlParserStatus begins is written to 'status', as 'qmlRegisterType' of
//  C++ finds it: by it QML says when the object is complete.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QQuick3DTextureData(int *status) {
  *status = QQmlPrivate::StaticCastSelector<
      QQuick3DTextureData, QQmlParserStatus>::cast();
  return static_cast<int>(sizeof(CutePlacedQQuick3DTextureData));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QQuick3DTextureData *ritual_cute_place_QQuick3DTextureData(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQQuick3DTextureData(
      reinterpret_cast<CutePlacedQQuick3DTextureData::CuteEnd>(end));
}

//  QQuick3DTextureData::~QQuick3DTextureData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DTextureDataD1Ev(QQuick3DTextureData *self) {
  delete self;
}

//  const QByteArray QQuick3DTextureData::textureData() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK19QQuick3DTextureData11textureDataEv(
    const QQuick3DTextureData *self) {
  return new QByteArray(self->textureData());
}

//  void QQuick3DTextureData::setTextureData(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DTextureData14setTextureDataERK10QByteArray(
    QQuick3DTextureData *self,
    const QByteArray *data) {
  self->setTextureData(*data);
}

//  QSize QQuick3DTextureData::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK19QQuick3DTextureData4sizeEv(
    const QQuick3DTextureData *self) {
  return new QSize(self->size());
}

//  void QQuick3DTextureData::setSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DTextureData7setSizeERK5QSize(
    QQuick3DTextureData *self,
    const QSize *size) {
  self->setSize(*size);
}

//  int QQuick3DTextureData::depth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QQuick3DTextureData5depthEv(
    const QQuick3DTextureData *self) {
  return self->depth();
}

//  void QQuick3DTextureData::setDepth(int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DTextureData8setDepthEi(
    QQuick3DTextureData *self,
    int depth) {
  self->setDepth(depth);
}

//  Format QQuick3DTextureData::format() const
extern "C" Q_DECL_EXPORT
QQuick3DTextureData::Format ritual_ZNK19QQuick3DTextureData6formatEv(
    const QQuick3DTextureData *self) {
  return self->format();
}

//  void QQuick3DTextureData::setFormat(Format format)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DTextureData9setFormatENS_6FormatE(
    QQuick3DTextureData *self,
    QQuick3DTextureData::Format format) {
  self->setFormat(format);
}

//  bool QQuick3DTextureData::hasTransparency() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQuick3DTextureData15hasTransparencyEv(
    const QQuick3DTextureData *self) {
  return self->hasTransparency();
}

//  void QQuick3DTextureData::setHasTransparency(bool hasTransparency)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DTextureData18setHasTransparencyEb(
    QQuick3DTextureData *self,
    bool hasTransparency) {
  self->setHasTransparency(hasTransparency);
}

//  void QQuick3DTextureData::textureDataNodeDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DTextureData20textureDataNodeDirtyEv(
    QQuick3DTextureData *self) {
  self->textureDataNodeDirty();
}

//  void QQuick3DTextureData::markAllDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuick3DTextureData12markAllDirtyEv(
    QQuick3DTextureData *self) {
  self->markAllDirty();
}

//  a Python function taken by a CuteQQuick3DTextureData, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DTextureData(
    QQuick3DTextureData *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DTextureData *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DTextureData, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DTextureData() {
  return &QQuick3DTextureData::staticMetaObject;
}

//  QSSGRenderGraphObject
//      *QQuick3DTextureData::updateSpatialNode(QSSGRenderGraphObject *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_own_ZN19QQuick3DTextureData17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DTextureData *self,
    QSSGRenderGraphObject *node) {
  return static_cast<OwnQQuick3DTextureData *>(self)->OwnQQuick3DTextureData::updateSpatialNode(
      node);
}

//  void QQuick3DTextureData::markAllDirty()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuick3DTextureData12markAllDirtyEv(
    QQuick3DTextureData *self) {
  static_cast<OwnQQuick3DTextureData *>(self)->OwnQQuick3DTextureData::markAllDirty();
}
