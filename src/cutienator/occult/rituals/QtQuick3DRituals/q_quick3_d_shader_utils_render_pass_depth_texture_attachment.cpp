//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/6.12.0/QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuick3DShaderUtilsRenderPassDepthTextureAttachment that Python can take functions over in. Every QQuick3DShaderUtilsRenderPassDepthTextureAttachment
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall0)(const void *, int *);
typedef int (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall1)(const void *, int *);
typedef void * (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall2)(const void *, int, int *);
typedef void * (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall3)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall4)(const void *, int *);
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall5)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall6)(const void *, int *);
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall7)(const void *, int *);
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall8)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall10)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall11)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall12)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall13)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall14)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachment : public QQuick3DShaderUtilsRenderPassDepthTextureAttachment {
public:
  using QQuick3DShaderUtilsRenderPassDepthTextureAttachment::QQuick3DShaderUtilsRenderPassDepthTextureAttachment;
  void *taken[16] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN32QQuick3DShaderUtilsRenderCommand12cloneCommandEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QQuick3DShaderUtilsRenderCommand11bufferCountEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK32QQuick3DShaderUtilsRenderCommand8bufferAtEi")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject17updateSpatialNodeEP21QSSGRenderGraphObject")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject12markAllDirtyEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QQuick3DObject7preSyncEv")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QSSGCommand
  //      *QQuick3DShaderUtilsRenderPassDepthTextureAttachment::cloneComman
  //      d()
  QSSGCommand *cloneCommand() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall0 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSSGCommand *>(given);
    }
    return QQuick3DShaderUtilsRenderPassDepthTextureAttachment::cloneCommand();
  }

  //  int QQuick3DShaderUtilsRenderCommand::bufferCount() const
  int bufferCount() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall1 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QQuick3DShaderUtilsRenderCommand::bufferCount();
  }

  //  QQuick3DShaderUtilsBuffer
  //      *QQuick3DShaderUtilsRenderCommand::bufferAt(int idx) const
  QQuick3DShaderUtilsBuffer *bufferAt(int idx) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall2 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall2>(taken[2]);
      void * given = call(this, idx, &handled);
      if (handled) return static_cast<QQuick3DShaderUtilsBuffer *>(given);
    }
    return QQuick3DShaderUtilsRenderCommand::bufferAt(idx);
  }

  //  QSSGRenderGraphObject
  //      *QQuick3DObject::updateSpatialNode(QSSGRenderGraphObject *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall3 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall3>(taken[3]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DObject::updateSpatialNode(node);
  }

  //  void QQuick3DObject::markAllDirty()
  void markAllDirty() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall4 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::markAllDirty();
  }

  //  void QQuick3DObject::itemChange(ItemChange a0, const ItemChangeData
  //      &a1)
  void itemChange(
      QQuick3DObject::ItemChange a0,
      const QQuick3DObject::ItemChangeData &a1) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall5 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall5>(taken[5]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall6 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall7 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall8 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall9 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall9>(taken[9]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall10 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall10>(taken[10]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall11 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall12 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall13 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall14 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall14>(taken[14]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall15 call = reinterpret_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachmentCall15>(taken[15]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QQuick3DShaderUtilsRenderPassDepthTextureAttachment::metaObject();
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
    return QQuick3DShaderUtilsRenderPassDepthTextureAttachment::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *QQuick3DShaderUtilsRenderPassDepthTextureAttachment::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK51QQuick3DShaderUtilsRenderPassDepthTextureAttachment10metaObjectEv(
    const QQuick3DShaderUtilsRenderPassDepthTextureAttachment *self) {
  return self->metaObject();
}

//  void
//      *QQuick3DShaderUtilsRenderPassDepthTextureAttachment::qt_metacast(con
//      st char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN51QQuick3DShaderUtilsRenderPassDepthTextureAttachment11qt_metacastEPKc(
    QQuick3DShaderUtilsRenderPassDepthTextureAttachment *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DShaderUtilsRenderPassDepthTextureAttachment::qt_metacall(QMet
//      aObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN51QQuick3DShaderUtilsRenderPassDepthTextureAttachment11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DShaderUtilsRenderPassDepthTextureAttachment *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DShaderUtilsRenderPassDepthTextureAttachment::tr(const
//      char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN51QQuick3DShaderUtilsRenderPassDepthTextureAttachment2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(
      QQuick3DShaderUtilsRenderPassDepthTextureAttachment::tr(
          s,
          c,
          n));
}

//  QQuick3DShaderUtilsRenderPassDepthTextureAttachment::QQuick3DShaderUtilsR
//      enderPassDepthTextureAttachment()
extern "C" Q_DECL_EXPORT
QQuick3DShaderUtilsRenderPassDepthTextureAttachment *ritual_ZN51QQuick3DShaderUtilsRenderPassDepthTextureAttachmentC1Ev() {
  return new CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachment();
}

//  QQuick3DShaderUtilsRenderPassDepthTextureAttachment::~QQuick3DShaderUtils
//      RenderPassDepthTextureAttachment()
extern "C" Q_DECL_EXPORT
void ritual_ZN51QQuick3DShaderUtilsRenderPassDepthTextureAttachmentD1Ev(
    QQuick3DShaderUtilsRenderPassDepthTextureAttachment *self) {
  delete self;
}

//  QSSGCommand
//      *QQuick3DShaderUtilsRenderPassDepthTextureAttachment::cloneCommand()
extern "C" Q_DECL_EXPORT
QSSGCommand *ritual_ZN51QQuick3DShaderUtilsRenderPassDepthTextureAttachment12cloneCommandEv(
    QQuick3DShaderUtilsRenderPassDepthTextureAttachment *self) {
  return self->cloneCommand();
}

//  a Python function taken by a
//      CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachment, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DShaderUtilsRenderPassDepthTextureAttachment(
    QQuick3DShaderUtilsRenderPassDepthTextureAttachment *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DShaderUtilsRenderPassDepthTextureAttachment *>(self)->take(key, call);
}

//  the method list moc wrote for
//      QQuick3DShaderUtilsRenderPassDepthTextureAttachment, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DShaderUtilsRenderPassDepthTextureAttachment() {
  return &QQuick3DShaderUtilsRenderPassDepthTextureAttachment::staticMetaObject;
}

//  QSSGCommand
//      *QQuick3DShaderUtilsRenderPassDepthTextureAttachment::cloneCommand()
extern "C" Q_DECL_EXPORT
QSSGCommand *ritual_own_ZN51QQuick3DShaderUtilsRenderPassDepthTextureAttachment12cloneCommandEv(
    QQuick3DShaderUtilsRenderPassDepthTextureAttachment *self) {
  return self->QQuick3DShaderUtilsRenderPassDepthTextureAttachment::cloneCommand();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QQuick3DShaderUtilsRenderPassTexture>
//      QQuick3DShaderUtilsRenderPassDepthTextureAttachment::target
extern "C" Q_DECL_EXPORT
QQuick3DShaderUtilsRenderPassTexture *ritual_get_51QQuick3DShaderUtilsRenderPassDepthTextureAttachment6target(
    QQuick3DShaderUtilsRenderPassDepthTextureAttachment *self) {
  return (self->target).data();
}

//  writes the data member QPointer<QQuick3DShaderUtilsRenderPassTexture>
//      QQuick3DShaderUtilsRenderPassDepthTextureAttachment::target
extern "C" Q_DECL_EXPORT
void ritual_set_51QQuick3DShaderUtilsRenderPassDepthTextureAttachment6target(
    QQuick3DShaderUtilsRenderPassDepthTextureAttachment *self,
    QQuick3DShaderUtilsRenderPassTexture *value) {
  self->target = QPointer<QQuick3DShaderUtilsRenderPassTexture>(value);
}
