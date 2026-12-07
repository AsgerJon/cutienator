//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dshaderutils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dshaderutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuick3DShaderUtilsTextureInput that Python can take functions over in. Every QQuick3DShaderUtilsTextureInput
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQQuick3DShaderUtilsTextureInputCall0)(const void *, QSSGRenderGraphObject *, int *);
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall1)(const void *, int *);
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall2)(const void *, int, const QQuick3DObject::ItemChangeData *, int *);
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall3)(const void *, int *);
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall4)(const void *, int *);
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DShaderUtilsTextureInputCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuick3DShaderUtilsTextureInputCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuick3DShaderUtilsTextureInputCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuick3DShaderUtilsTextureInput : public QQuick3DShaderUtilsTextureInput {
public:
  using QQuick3DShaderUtilsTextureInput::QQuick3DShaderUtilsTextureInput;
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
  //      *QQuick3DObject::updateSpatialNode(QSSGRenderGraphObject *node)
  QSSGRenderGraphObject *updateSpatialNode(
      QSSGRenderGraphObject *node) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall0 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall0>(taken[0]);
      void * given = call(this, node, &handled);
      if (handled) return static_cast<QSSGRenderGraphObject *>(given);
    }
    return QQuick3DObject::updateSpatialNode(node);
  }

  //  void QQuick3DObject::markAllDirty()
  void markAllDirty() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall1 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall1>(taken[1]);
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
    if (taken[2]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall2 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall2>(taken[2]);
      call(this, static_cast<int>(a0), &a1, &handled);
      if (handled) return;
    }
    QQuick3DObject::itemChange(a0, a1);
  }

  //  void QQuick3DObject::classBegin()
  void classBegin() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall3 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::classBegin();
  }

  //  void QQuick3DObject::componentComplete()
  void componentComplete() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall4 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::componentComplete();
  }

  //  void QQuick3DObject::preSync()
  void preSync() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall5 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObject::preSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall6 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall6>(taken[6]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall7 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall7>(taken[7]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall8 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall9 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall10 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall11 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall11>(taken[11]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuick3DShaderUtilsTextureInputCall12 call = reinterpret_cast<CuteQQuick3DShaderUtilsTextureInputCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QQuick3DShaderUtilsTextureInput::metaObject();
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
    return QQuick3DShaderUtilsTextureInput::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuick3DShaderUtilsTextureInput::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QQuick3DShaderUtilsTextureInput10metaObjectEv(
    const QQuick3DShaderUtilsTextureInput *self) {
  return self->metaObject();
}

//  void *QQuick3DShaderUtilsTextureInput::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN31QQuick3DShaderUtilsTextureInput11qt_metacastEPKc(
    QQuick3DShaderUtilsTextureInput *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuick3DShaderUtilsTextureInput::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN31QQuick3DShaderUtilsTextureInput11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuick3DShaderUtilsTextureInput *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuick3DShaderUtilsTextureInput::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QQuick3DShaderUtilsTextureInput2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuick3DShaderUtilsTextureInput::tr(s, c, n));
}

//  QQuick3DShaderUtilsTextureInput::QQuick3DShaderUtilsTextureInput(QQuick3D
//      Object *p)
extern "C" Q_DECL_EXPORT
QQuick3DShaderUtilsTextureInput *ritual_ZN31QQuick3DShaderUtilsTextureInputC1EP14QQuick3DObject(
    QQuick3DObject *p) {
  return new CuteQQuick3DShaderUtilsTextureInput(p);
}

//  QQuick3DShaderUtilsTextureInput::~QQuick3DShaderUtilsTextureInput()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DShaderUtilsTextureInputD1Ev(
    QQuick3DShaderUtilsTextureInput *self) {
  delete self;
}

//  QQuick3DTexture *QQuick3DShaderUtilsTextureInput::texture() const
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_ZNK31QQuick3DShaderUtilsTextureInput7textureEv(
    const QQuick3DShaderUtilsTextureInput *self) {
  return self->texture();
}

//  void QQuick3DShaderUtilsTextureInput::setTexture(QQuick3DTexture
//      *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DShaderUtilsTextureInput10setTextureEP15QQuick3DTexture(
    QQuick3DShaderUtilsTextureInput *self,
    QQuick3DTexture *texture) {
  self->setTexture(texture);
}

//  void QQuick3DShaderUtilsTextureInput::textureChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DShaderUtilsTextureInput14textureChangedEv(
    QQuick3DShaderUtilsTextureInput *self) {
  self->textureChanged();
}

//  void QQuick3DShaderUtilsTextureInput::enabledChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QQuick3DShaderUtilsTextureInput14enabledChangedEv(
    QQuick3DShaderUtilsTextureInput *self) {
  self->enabledChanged();
}

//  a Python function taken by a CuteQQuick3DShaderUtilsTextureInput, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DShaderUtilsTextureInput(
    QQuick3DShaderUtilsTextureInput *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DShaderUtilsTextureInput *>(self)->take(key, call);
}

//  the method list moc wrote for QQuick3DShaderUtilsTextureInput, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuick3DShaderUtilsTextureInput() {
  return &QQuick3DShaderUtilsTextureInput::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  reads the data member QQuick3DTexture *
//      QQuick3DShaderUtilsTextureInput::m_texture
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_get_31QQuick3DShaderUtilsTextureInput9m_texture(
    QQuick3DShaderUtilsTextureInput *self) {
  return self->m_texture;
}

//  writes the data member QQuick3DTexture *
//      QQuick3DShaderUtilsTextureInput::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_31QQuick3DShaderUtilsTextureInput9m_texture(
    QQuick3DShaderUtilsTextureInput *self,
    QQuick3DTexture *value) {
  self->m_texture = value;
}

//  reads the data member bool QQuick3DShaderUtilsTextureInput::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_31QQuick3DShaderUtilsTextureInput7enabled(
    QQuick3DShaderUtilsTextureInput *self) {
  return self->enabled;
}

//  writes the data member bool QQuick3DShaderUtilsTextureInput::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_31QQuick3DShaderUtilsTextureInput7enabled(
    QQuick3DShaderUtilsTextureInput *self,
    bool value) {
  self->enabled = value;
}

//  reads the data member QByteArray QQuick3DShaderUtilsTextureInput::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_31QQuick3DShaderUtilsTextureInput4name(
    QQuick3DShaderUtilsTextureInput *self) {
  return &self->name;
}

//  writes the data member QByteArray QQuick3DShaderUtilsTextureInput::name
extern "C" Q_DECL_EXPORT
void ritual_set_31QQuick3DShaderUtilsTextureInput4name(
    QQuick3DShaderUtilsTextureInput *self,
    const QByteArray *value) {
  self->name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QQuick3DShaderUtilsTextureInput *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QQuick3DShaderUtilsTextureInput *> *ritual_qset_make_QQuick3DShaderUtilsTextureInput_ptr() {
  return new QSet<QQuick3DShaderUtilsTextureInput *>();
}

//  void QSet<QQuick3DShaderUtilsTextureInput *>::insert(const
//      QQuick3DShaderUtilsTextureInput * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QQuick3DShaderUtilsTextureInput_ptr(
    QSet<QQuick3DShaderUtilsTextureInput *> *self,
    QQuick3DShaderUtilsTextureInput *element) {
  self->insert(element);
}

//  qsizetype QSet<QQuick3DShaderUtilsTextureInput *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QQuick3DShaderUtilsTextureInput_ptr(
    const QSet<QQuick3DShaderUtilsTextureInput *> *self) {
  return self->size();
}

//  const QQuick3DShaderUtilsTextureInput *
//      &QSet<QQuick3DShaderUtilsTextureInput *>::const_iterator::operator*()
//      const
extern "C" Q_DECL_EXPORT
QQuick3DShaderUtilsTextureInput *ritual_qset_at_QQuick3DShaderUtilsTextureInput_ptr(
    const QSet<QQuick3DShaderUtilsTextureInput *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QQuick3DShaderUtilsTextureInput *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QQuick3DShaderUtilsTextureInput_ptr(
    QSet<QQuick3DShaderUtilsTextureInput *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSet<QQuick3DShaderUtilsTextureInput *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QQuick3DShaderUtilsTextureInput_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QQuick3DShaderUtilsTextureInput *>>());
}

//  the QMetaSequence of QSet<QQuick3DShaderUtilsTextureInput *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QQuick3DShaderUtilsTextureInput_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QQuick3DShaderUtilsTextureInput *>>());
}
