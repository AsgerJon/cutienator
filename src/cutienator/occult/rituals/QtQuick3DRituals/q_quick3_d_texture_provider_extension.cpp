//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/qquick3dtextureproviderextension.h, Qt 6.12.0. Edited by hand
//  on 2026-12-22: ritual_cute_placed_size_QQuick3DTextureProviderExtension
//  and ritual_cute_place_QQuick3DTextureProviderExtension added, for a class
//  of Python that is a type of QML (the ledger's P197). Kept as they are
//  when RitualGenerator writes the file again.
#include <QtQml/qqml.h>
#include <QtQuick3D/qquick3dtextureproviderextension.h>
#include <QtCore/qstring.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuick3DTextureProviderExtension may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuick3DTextureProviderExtension : QQuick3DTextureProviderExtension {
  using QQuick3DTextureProviderExtension::event;
  using QQuick3DTextureProviderExtension::updateSpatialNode;
};

//  A QQuick3DTextureProviderExtension that Python can take functions over in. Every QQuick3DTextureProviderExtension
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DTextureProviderExtensionCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void * (*CuteQQuick3DTextureProviderExtensionCall1)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DTextureProviderExtensionCall2)(const void *, int *);
typedef void (*CuteQQuick3DTextureProviderExtensionCall3)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DTextureProviderExtensionCall4)(const void *, int *);
typedef void (*CuteQQuick3DTextureProviderExtensionCall5)(const void *, int *);
typedef void (*CuteQQuick3DTextureProviderExtensionCall6)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DTextureProviderExtensionCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureProviderExtensionCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureProviderExtensionCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureProviderExtensionCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureProviderExtensionCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DTextureProviderExtensionCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DTextureProviderExtension : public QQuick3DTextureProviderExtension {
public:
  using QQuick3DTextureProviderExtension::QQuick3DTextureProviderExtension;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[6] = call;
      return true;
    }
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

#if !defined(QT_NO_QOBJECT)
  //  bool QQuick3DTextureProviderExtension::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureProviderExtensionCall0 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuick3DTextureProviderExtension::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  QSSGRenderGraphObject *QQuick3DTextureProviderExtension::updateSpatia
  //      lNode(QSSGRenderGraphObject *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureProviderExtensionCall1 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, node, &cuteHandled);
      if (cuteHandled) return static_cast<QSSGRenderGraphObject *>(cuteGiven);
    }
    return QQuick3DTextureProviderExtension::updateSpatialNode(node);
  }

  //  void QQuick3DObject::markAllDirty()
  void markAllDirty() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureProviderExtensionCall2 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::markAllDirty();
  }

  //  void QQuick3DObject::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureProviderExtensionCall3 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall3>(taken[3]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureProviderExtensionCall4 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureProviderExtensionCall5 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureProviderExtensionCall6 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuick3DTextureProviderExtensionCall7 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall7>(taken[7]);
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
      CuteQQuick3DTextureProviderExtensionCall8 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall8>(taken[8]);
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
      CuteQQuick3DTextureProviderExtensionCall9 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall9>(taken[9]);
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
      CuteQQuick3DTextureProviderExtensionCall10 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall10>(taken[10]);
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
      CuteQQuick3DTextureProviderExtensionCall11 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall11>(taken[11]);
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
      CuteQQuick3DTextureProviderExtensionCall12 cuteCall = reinterpret_cast<CuteQQuick3DTextureProviderExtensionCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DTextureProviderExtension::metaObject();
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
    return QQuick3DTextureProviderExtension::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DTextureProviderExtension::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK32QQuick3DTextureProviderExtension10metaObjectEv(
    const QQuick3DTextureProviderExtension *self) {
  return self->metaObject();
}

//  void *QQuick3DTextureProviderExtension::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN32QQuick3DTextureProviderExtension11qt_metacastEPKc(
    QQuick3DTextureProviderExtension *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DTextureProviderExtension::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN32QQuick3DTextureProviderExtension11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DTextureProviderExtension *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DTextureProviderExtension::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN32QQuick3DTextureProviderExtension2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DTextureProviderExtension::tr(s, c, n));
}

//  QQuick3DTextureProviderExtension::QQuick3DTextureProviderExtension(QQuick
//      3DObject *parent)
extern "C" Q_DECL_EXPORT
QQuick3DTextureProviderExtension *ritual_ZN32QQuick3DTextureProviderExtensionC1EP14QQuick3DObject(
    QQuick3DObject *parent) {
  return new CuteQQuick3DTextureProviderExtension(parent);
}

//  By hand on 2026-12-22 (the ledger's P197): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that is
//  a type of QML. It is to QML what Qt's own 'QQmlPrivate::QQmlElement' is:
//  as it goes, QML lets go of it first, by the function 'end' a ritual of
//  QtQml hands over, and its memory is given back without its size, as QML
//  keeps more behind it.
class CutePlacedQQuick3DTextureProviderExtension final
    : public CuteQQuick3DTextureProviderExtension {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQQuick3DTextureProviderExtension(CuteEnd end)
      : CuteQQuick3DTextureProviderExtension(nullptr), cuteEnd(end) {}
  ~CutePlacedQQuick3DTextureProviderExtension() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. How many bytes into it its
//  QQmlParserStatus begins is written to 'status', as 'qmlRegisterType' of
//  C++ finds it: by it QML says when the object is complete.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QQuick3DTextureProviderExtension(int *status) {
  *status = QQmlPrivate::StaticCastSelector<
      QQuick3DTextureProviderExtension, QQmlParserStatus>::cast();
  return static_cast<int>(sizeof(CutePlacedQQuick3DTextureProviderExtension));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QQuick3DTextureProviderExtension *ritual_cute_place_QQuick3DTextureProviderExtension(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQQuick3DTextureProviderExtension(
      reinterpret_cast<CutePlacedQQuick3DTextureProviderExtension::CuteEnd>(end));
}

//  QQuick3DTextureProviderExtension::~QQuick3DTextureProviderExtension()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuick3DTextureProviderExtensionD1Ev(
    QQuick3DTextureProviderExtension *self) {
  delete self;
}

//  SamplerHint QQuick3DTextureProviderExtension::samplerHint() const
extern "C" Q_DECL_EXPORT
QQuick3DTextureProviderExtension::SamplerHint ritual_ZNK32QQuick3DTextureProviderExtension11samplerHintEv(
    const QQuick3DTextureProviderExtension *self) {
  return self->samplerHint();
}

//  void QQuick3DTextureProviderExtension::setSamplerHint(SamplerHint
//      newSamplerHint)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuick3DTextureProviderExtension14setSamplerHintENS_11SamplerHintE(
    QQuick3DTextureProviderExtension *self,
    QQuick3DTextureProviderExtension::SamplerHint newSamplerHint) {
  self->setSamplerHint(newSamplerHint);
}

//  void QQuick3DTextureProviderExtension::samplerHintChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuick3DTextureProviderExtension18samplerHintChangedEv(
    QQuick3DTextureProviderExtension *self) {
  self->samplerHintChanged();
}

//  void QQuick3DTextureProviderExtension::surfaceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQuick3DTextureProviderExtension14surfaceChangedEv(
    QQuick3DTextureProviderExtension *self) {
  self->surfaceChanged();
}

//  bool QQuick3DTextureProviderExtension::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN32QQuick3DTextureProviderExtension5eventEP6QEvent(
    QQuick3DTextureProviderExtension *self,
    QEvent *event) {
  return self->event(event);
}

//  a Python function taken by a CuteQQuick3DTextureProviderExtension, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DTextureProviderExtension(
    QQuick3DTextureProviderExtension *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DTextureProviderExtension *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DTextureProviderExtension, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DTextureProviderExtension() {
  return &QQuick3DTextureProviderExtension::staticMetaObject;
}

//  bool QQuick3DTextureProviderExtension::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN32QQuick3DTextureProviderExtension5eventEP6QEvent(
    QQuick3DTextureProviderExtension *self,
    QEvent *event) {
  return static_cast<OwnQQuick3DTextureProviderExtension *>(self)->OwnQQuick3DTextureProviderExtension::event(
      event);
}

//  QSSGRenderGraphObject *QQuick3DTextureProviderExtension::updateSpatialNod
//      e(QSSGRenderGraphObject *node)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_own_ZN32QQuick3DTextureProviderExtension17updateSpatialNodeEP21QSSGRenderGraphObject(
    QQuick3DTextureProviderExtension *self,
    QSSGRenderGraphObject *node) {
  return static_cast<OwnQQuick3DTextureProviderExtension *>(self)->OwnQQuick3DTextureProviderExtension::updateSpatialNode(
      node);
}
