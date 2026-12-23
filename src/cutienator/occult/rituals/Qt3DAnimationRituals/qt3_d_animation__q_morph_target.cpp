//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qmorphtarget.h, Qt 6.12.0. Changes made here are lost, save
//  what 'setAttributes', 'addAttribute' and 'fromGeometry' do after Qt's
//  own, written by hand on 2026-12-23, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <Qt3DAnimation/qmorphtarget.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <Qt3DCore/Qt3DCore>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  By hand on 2026-12-23 (the ledger's P251): Qt reads through the address of
//  an attribute that is gone. A second look at the same one does nothing.
static Qt3DAnimation::QMorphTarget *cuteFollowAttributes(
    Qt3DAnimation::QMorphTarget *self) {
  const auto attributes = self->attributeList();
  for (Qt3DCore::QAttribute *const attribute : attributes)
    if (attribute)
      QObject::connect(
          attribute, &QObject::destroyed, self,
          [self, attribute] { self->removeAttribute(attribute); },
          Qt::DirectConnection);
  return self;
}

//  A Qt3DAnimation::QMorphTarget that Python can take functions over in. Every Qt3DAnimation::QMorphTarget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QMorphTargetCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DAnimation_QMorphTargetCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphTargetCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphTargetCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphTargetCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphTargetCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DAnimation_QMorphTargetCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DAnimation_QMorphTarget : public Qt3DAnimation::QMorphTarget {
public:
  using Qt3DAnimation::QMorphTarget::QMorphTarget;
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
      CuteQt3DAnimation_QMorphTargetCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphTargetCall0>(taken[0]);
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
      CuteQt3DAnimation_QMorphTargetCall1 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphTargetCall1>(taken[1]);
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
      CuteQt3DAnimation_QMorphTargetCall2 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphTargetCall2>(taken[2]);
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
      CuteQt3DAnimation_QMorphTargetCall3 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphTargetCall3>(taken[3]);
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
      CuteQt3DAnimation_QMorphTargetCall4 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphTargetCall4>(taken[4]);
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
      CuteQt3DAnimation_QMorphTargetCall5 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphTargetCall5>(taken[5]);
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
      CuteQt3DAnimation_QMorphTargetCall6 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphTargetCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DAnimation::QMorphTarget::metaObject();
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
    return Qt3DAnimation::QMorphTarget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DAnimation::QMorphTarget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13Qt3DAnimation12QMorphTarget10metaObjectEv(
    const Qt3DAnimation::QMorphTarget *self) {
  return self->metaObject();
}

//  void *Qt3DAnimation::QMorphTarget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13Qt3DAnimation12QMorphTarget11qt_metacastEPKc(
    Qt3DAnimation::QMorphTarget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DAnimation::QMorphTarget::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation12QMorphTarget11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DAnimation::QMorphTarget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DAnimation::QMorphTarget::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13Qt3DAnimation12QMorphTarget2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DAnimation::QMorphTarget::tr(s, c, n));
}

//  Qt3DAnimation::QMorphTarget::QMorphTarget(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_ZN13Qt3DAnimation12QMorphTargetC1EP7QObject(
    QObject *parent) {
  return new CuteQt3DAnimation_QMorphTarget(parent);
}

//  QList<Qt3DCore::QAttribute *>
//      Qt3DAnimation::QMorphTarget::attributeList() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QAttribute *> *ritual_ZNK13Qt3DAnimation12QMorphTarget13attributeListEv(
    const Qt3DAnimation::QMorphTarget *self) {
  return new QList<Qt3DCore::QAttribute *>(self->attributeList());
}

//  QStringList Qt3DAnimation::QMorphTarget::attributeNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK13Qt3DAnimation12QMorphTarget14attributeNamesEv(
    const Qt3DAnimation::QMorphTarget *self) {
  return new QList<QString>(self->attributeNames());
}

//  void Qt3DAnimation::QMorphTarget::setAttributes(const
//      QList<Qt3DCore::QAttribute *> &attributes)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation12QMorphTarget13setAttributesERK5QListIPN8Qt3DCore10QAttributeEE(
    Qt3DAnimation::QMorphTarget *self,
    const QList<Qt3DCore::QAttribute *> *attributes) {
  self->setAttributes(*attributes);
  cuteFollowAttributes(self);
}

//  void Qt3DAnimation::QMorphTarget::addAttribute(Qt3DCore::QAttribute
//      *attribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation12QMorphTarget12addAttributeEPN8Qt3DCore10QAttributeE(
    Qt3DAnimation::QMorphTarget *self,
    Qt3DCore::QAttribute *attribute) {
  self->addAttribute(attribute);
  cuteFollowAttributes(self);
}

//  void Qt3DAnimation::QMorphTarget::removeAttribute(Qt3DCore::QAttribute
//      *attribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation12QMorphTarget15removeAttributeEPN8Qt3DCore10QAttributeE(
    Qt3DAnimation::QMorphTarget *self,
    Qt3DCore::QAttribute *attribute) {
  self->removeAttribute(attribute);
}

//  QMorphTarget
//      *Qt3DAnimation::QMorphTarget::fromGeometry(Qt3DCore::QGeometry
//      *geometry, const QStringList &attributes)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_ZN13Qt3DAnimation12QMorphTarget12fromGeometryEPN8Qt3DCore9QGeometryERK5QListI7QStringE(
    Qt3DCore::QGeometry *geometry,
    const QList<QString> *attributes) {
  return cuteFollowAttributes(
      Qt3DAnimation::QMorphTarget::fromGeometry(geometry, *attributes));
}

//  void Qt3DAnimation::QMorphTarget::attributeNamesChanged(const QStringList
//      &attributeNames)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation12QMorphTarget21attributeNamesChangedERK5QListI7QStringE(
    Qt3DAnimation::QMorphTarget *self,
    const QList<QString> *attributeNames) {
  self->attributeNamesChanged(*attributeNames);
}



//  a QList<Qt3DCore::QAttribute *> a ritual of Qt3DAnimation::QMorphTarget
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QMorphTarget__QList_Qt3DCore_QAttribute(
    QList<Qt3DCore::QAttribute *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<Qt3DAnimation::QMorphTarget *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QMorphTarget *> *ritual_list_make_Qt3DAnimation__QMorphTarget_ptr() {
  return new QList<Qt3DAnimation::QMorphTarget *>();
}

//  void QList<Qt3DAnimation::QMorphTarget *>::append(const
//      Qt3DAnimation::QMorphTarget * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__QMorphTarget_ptr(
    QList<Qt3DAnimation::QMorphTarget *> *self,
    Qt3DAnimation::QMorphTarget *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DAnimation::QMorphTarget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__QMorphTarget_ptr(
    const QList<Qt3DAnimation::QMorphTarget *> *self) {
  return self->size();
}

//  const Qt3DAnimation::QMorphTarget * &QList<Qt3DAnimation::QMorphTarget
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_list_at_Qt3DAnimation__QMorphTarget_ptr(
    const QList<Qt3DAnimation::QMorphTarget *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DAnimation::QMorphTarget *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__QMorphTarget_ptr(
    QList<Qt3DAnimation::QMorphTarget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DAnimation::QMorphTarget *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__QMorphTarget_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::QMorphTarget *>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::QMorphTarget *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__QMorphTarget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::QMorphTarget *>>());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a Python function taken by a CuteQt3DAnimation_QMorphTarget, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QMorphTarget(
    Qt3DAnimation::QMorphTarget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QMorphTarget *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DAnimation::QMorphTarget, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DAnimation_QMorphTarget() {
  return &Qt3DAnimation::QMorphTarget::staticMetaObject;
}
