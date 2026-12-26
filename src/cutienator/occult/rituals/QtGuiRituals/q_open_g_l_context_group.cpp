//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qopenglcontext.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtGui/qtguiglobal.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>
#if !defined(QT_NO_OPENGL)
#include <QtGui/qopenglcontext.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QOpenGLContextGroup that Python can take functions over in. Every QOpenGLContextGroup
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpenGLContextGroupCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpenGLContextGroupCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLContextGroupCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLContextGroupCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLContextGroupCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLContextGroupCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLContextGroupCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOpenGLContextGroup : public QOpenGLContextGroup {
public:
  using QOpenGLContextGroup::QOpenGLContextGroup;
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
      CuteQOpenGLContextGroupCall0 call = reinterpret_cast<CuteQOpenGLContextGroupCall0>(taken[0]);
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
      CuteQOpenGLContextGroupCall1 call = reinterpret_cast<CuteQOpenGLContextGroupCall1>(taken[1]);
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
      CuteQOpenGLContextGroupCall2 call = reinterpret_cast<CuteQOpenGLContextGroupCall2>(taken[2]);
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
      CuteQOpenGLContextGroupCall3 call = reinterpret_cast<CuteQOpenGLContextGroupCall3>(taken[3]);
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
      CuteQOpenGLContextGroupCall4 call = reinterpret_cast<CuteQOpenGLContextGroupCall4>(taken[4]);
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
      CuteQOpenGLContextGroupCall5 call = reinterpret_cast<CuteQOpenGLContextGroupCall5>(taken[5]);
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
      CuteQOpenGLContextGroupCall6 call = reinterpret_cast<CuteQOpenGLContextGroupCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QOpenGLContextGroup::metaObject();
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
    return QOpenGLContextGroup::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QOpenGLContextGroup::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QOpenGLContextGroup10metaObjectEv(
    const QOpenGLContextGroup *self) {
  return self->metaObject();
}

//  void *QOpenGLContextGroup::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QOpenGLContextGroup11qt_metacastEPKc(
    QOpenGLContextGroup *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOpenGLContextGroup::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QOpenGLContextGroup11qt_metacallEN11QMetaObject4CallEiPPv(
    QOpenGLContextGroup *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOpenGLContextGroup::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QOpenGLContextGroup2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QOpenGLContextGroup::tr(s, c, n));
}



//  QOpenGLContextGroup::~QOpenGLContextGroup()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QOpenGLContextGroupD1Ev(QOpenGLContextGroup *self) {
  delete self;
}

//  QList<QOpenGLContext *> QOpenGLContextGroup::shares() const
extern "C" Q_DECL_EXPORT
QList<QOpenGLContext *> *ritual_ZNK19QOpenGLContextGroup6sharesEv(
    const QOpenGLContextGroup *self) {
  return new QList<QOpenGLContext *>(self->shares());
}

//  QOpenGLContextGroup *QOpenGLContextGroup::currentContextGroup()
extern "C" Q_DECL_EXPORT
QOpenGLContextGroup *ritual_ZN19QOpenGLContextGroup19currentContextGroupEv() {
  return QOpenGLContextGroup::currentContextGroup();
}


//  a Python function taken by a CuteQOpenGLContextGroup, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpenGLContextGroup(
    QOpenGLContextGroup *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpenGLContextGroup *>(self)->take(key, call);
}

//  the method list moc wrote for QOpenGLContextGroup, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOpenGLContextGroup() {
  return &QOpenGLContextGroup::staticMetaObject;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)

//  QList<QOpenGLContextGroup *>::QList()
extern "C" Q_DECL_EXPORT
QList<QOpenGLContextGroup *> *ritual_list_make_QOpenGLContextGroup_ptr() {
  return new QList<QOpenGLContextGroup *>();
}

//  void QList<QOpenGLContextGroup *>::append(const QOpenGLContextGroup *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QOpenGLContextGroup_ptr(
    QList<QOpenGLContextGroup *> *self,
    QOpenGLContextGroup *element) {
  self->append(element);
}

//  qsizetype QList<QOpenGLContextGroup *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QOpenGLContextGroup_ptr(
    const QList<QOpenGLContextGroup *> *self) {
  return self->size();
}

//  const QOpenGLContextGroup * &QList<QOpenGLContextGroup *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QOpenGLContextGroup *ritual_list_at_QOpenGLContextGroup_ptr(
    const QList<QOpenGLContextGroup *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QOpenGLContextGroup *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QOpenGLContextGroup_ptr(
    QList<QOpenGLContextGroup *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  the QMetaType of QList<QOpenGLContextGroup *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QOpenGLContextGroup_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QOpenGLContextGroup *>>());
}

//  the QMetaSequence of QList<QOpenGLContextGroup *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QOpenGLContextGroup_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QOpenGLContextGroup *>>());
}

//  An address of a QOpenGLContextGroup and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQOpenGLContextGroup {
  QOpenGLContextGroup *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQOpenGLContextGroup &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QOpenGLContextGroup() {
  return new QMetaType(QMetaType::fromType<CuteSaidQOpenGLContextGroup>());
}

#endif  // !defined(QT_NO_OPENGL)
