//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qbuttongroup.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(buttongroup)
#if QT_CONFIG(buttongroup)
#include <QtWidgets/qbuttongroup.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(abstractbutton)
#include <QtWidgets/qabstractbutton.h>
#endif
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QButtonGroup that Python can take functions over in. Every QButtonGroup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQButtonGroupCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQButtonGroupCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQButtonGroupCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQButtonGroupCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQButtonGroupCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQButtonGroupCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQButtonGroupCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQButtonGroup : public QButtonGroup {
public:
  using QButtonGroup::QButtonGroup;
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
      CuteQButtonGroupCall0 call = reinterpret_cast<CuteQButtonGroupCall0>(taken[0]);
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
      CuteQButtonGroupCall1 call = reinterpret_cast<CuteQButtonGroupCall1>(taken[1]);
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
      CuteQButtonGroupCall2 call = reinterpret_cast<CuteQButtonGroupCall2>(taken[2]);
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
      CuteQButtonGroupCall3 call = reinterpret_cast<CuteQButtonGroupCall3>(taken[3]);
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
      CuteQButtonGroupCall4 call = reinterpret_cast<CuteQButtonGroupCall4>(taken[4]);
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
      CuteQButtonGroupCall5 call = reinterpret_cast<CuteQButtonGroupCall5>(taken[5]);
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
      CuteQButtonGroupCall6 call = reinterpret_cast<CuteQButtonGroupCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QButtonGroup::metaObject();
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
    return QButtonGroup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QButtonGroup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QButtonGroup10metaObjectEv(
    const QButtonGroup *self) {
  return self->metaObject();
}

//  void *QButtonGroup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QButtonGroup11qt_metacastEPKc(
    QButtonGroup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QButtonGroup::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QButtonGroup11qt_metacallEN11QMetaObject4CallEiPPv(
    QButtonGroup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QButtonGroup::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QButtonGroup2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QButtonGroup::tr(s, c, n));
}

//  QButtonGroup::QButtonGroup(QObject *parent)
extern "C" Q_DECL_EXPORT
QButtonGroup *ritual_ZN12QButtonGroupC1EP7QObject(QObject *parent) {
  return new CuteQButtonGroup(parent);
}

//  QButtonGroup::~QButtonGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroupD1Ev(QButtonGroup *self) {
  delete self;
}

//  void QButtonGroup::setExclusive(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup12setExclusiveEb(QButtonGroup *self, bool a0) {
  self->setExclusive(a0);
}

//  bool QButtonGroup::exclusive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QButtonGroup9exclusiveEv(const QButtonGroup *self) {
  return self->exclusive();
}

//  void QButtonGroup::addButton(QAbstractButton *a0, int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup9addButtonEP15QAbstractButtoni(
    QButtonGroup *self,
    QAbstractButton *a0,
    int id) {
  self->addButton(a0, id);
}

//  void QButtonGroup::removeButton(QAbstractButton *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup12removeButtonEP15QAbstractButton(
    QButtonGroup *self,
    QAbstractButton *a0) {
  self->removeButton(a0);
}

//  QList<QAbstractButton *> QButtonGroup::buttons() const
extern "C" Q_DECL_EXPORT
QList<QAbstractButton *> *ritual_ZNK12QButtonGroup7buttonsEv(
    const QButtonGroup *self) {
  return new QList<QAbstractButton *>(self->buttons());
}

//  QAbstractButton *QButtonGroup::checkedButton() const
extern "C" Q_DECL_EXPORT
QAbstractButton *ritual_ZNK12QButtonGroup13checkedButtonEv(
    const QButtonGroup *self) {
  return self->checkedButton();
}

//  QAbstractButton *QButtonGroup::button(int id) const
extern "C" Q_DECL_EXPORT
QAbstractButton *ritual_ZNK12QButtonGroup6buttonEi(
    const QButtonGroup *self,
    int id) {
  return self->button(id);
}

//  void QButtonGroup::setId(QAbstractButton *button, int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup5setIdEP15QAbstractButtoni(
    QButtonGroup *self,
    QAbstractButton *button,
    int id) {
  self->setId(button, id);
}

//  int QButtonGroup::id(QAbstractButton *button) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QButtonGroup2idEP15QAbstractButton(
    const QButtonGroup *self,
    QAbstractButton *button) {
  return self->id(button);
}

//  int QButtonGroup::checkedId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QButtonGroup9checkedIdEv(const QButtonGroup *self) {
  return self->checkedId();
}

//  void QButtonGroup::buttonClicked(QAbstractButton *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup13buttonClickedEP15QAbstractButton(
    QButtonGroup *self,
    QAbstractButton *a0) {
  self->buttonClicked(a0);
}

//  void QButtonGroup::buttonPressed(QAbstractButton *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup13buttonPressedEP15QAbstractButton(
    QButtonGroup *self,
    QAbstractButton *a0) {
  self->buttonPressed(a0);
}

//  void QButtonGroup::buttonReleased(QAbstractButton *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup14buttonReleasedEP15QAbstractButton(
    QButtonGroup *self,
    QAbstractButton *a0) {
  self->buttonReleased(a0);
}

//  void QButtonGroup::buttonToggled(QAbstractButton *a0, bool a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup13buttonToggledEP15QAbstractButtonb(
    QButtonGroup *self,
    QAbstractButton *a0,
    bool a1) {
  self->buttonToggled(a0, a1);
}

//  void QButtonGroup::idClicked(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup9idClickedEi(QButtonGroup *self, int a0) {
  self->idClicked(a0);
}

//  void QButtonGroup::idPressed(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup9idPressedEi(QButtonGroup *self, int a0) {
  self->idPressed(a0);
}

//  void QButtonGroup::idReleased(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup10idReleasedEi(QButtonGroup *self, int a0) {
  self->idReleased(a0);
}

//  void QButtonGroup::idToggled(int a0, bool a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QButtonGroup9idToggledEib(
    QButtonGroup *self,
    int a0,
    bool a1) {
  self->idToggled(a0, a1);
}

//  QButtonGroupPrivate *QButtonGroup::d_func()
extern "C" Q_DECL_EXPORT
QButtonGroupPrivate *ritual_ZN12QButtonGroup6d_funcEv(QButtonGroup *self) {
  return self->d_func();
}

//  const QButtonGroupPrivate *QButtonGroup::d_func() const
extern "C" Q_DECL_EXPORT
const QButtonGroupPrivate *ritual_ZNK12QButtonGroup6d_funcEv(
    const QButtonGroup *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQButtonGroup, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QButtonGroup(
    QButtonGroup *self,
    const char *key,
    void *call) {
  return static_cast<CuteQButtonGroup *>(self)->take(key, call);
}

//  the method list moc wrote for QButtonGroup, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QButtonGroup() {
  return &QButtonGroup::staticMetaObject;
}

#endif  // QT_CONFIG(buttongroup)
#endif  // QT_CONFIG(buttongroup)
