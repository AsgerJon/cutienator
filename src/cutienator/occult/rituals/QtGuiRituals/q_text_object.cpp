//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextobject.h>
#include <QtCore/qstring.h>
#include <QtGui/qtextformat.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QTextObject that Python can take functions over in. Every QTextObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTextObjectCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTextObjectCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextObjectCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextObjectCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextObjectCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextObjectCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextObjectCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTextObject : public QTextObject {
public:
  using QTextObject::QTextObject;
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
      CuteQTextObjectCall0 call = reinterpret_cast<CuteQTextObjectCall0>(taken[0]);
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
      CuteQTextObjectCall1 call = reinterpret_cast<CuteQTextObjectCall1>(taken[1]);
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
      CuteQTextObjectCall2 call = reinterpret_cast<CuteQTextObjectCall2>(taken[2]);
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
      CuteQTextObjectCall3 call = reinterpret_cast<CuteQTextObjectCall3>(taken[3]);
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
      CuteQTextObjectCall4 call = reinterpret_cast<CuteQTextObjectCall4>(taken[4]);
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
      CuteQTextObjectCall5 call = reinterpret_cast<CuteQTextObjectCall5>(taken[5]);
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
      CuteQTextObjectCall6 call = reinterpret_cast<CuteQTextObjectCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QTextObject::metaObject();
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
    return QTextObject::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTextObject::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QTextObject10metaObjectEv(
    const QTextObject *self) {
  return self->metaObject();
}

//  void *QTextObject::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QTextObject11qt_metacastEPKc(
    QTextObject *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTextObject::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QTextObject11qt_metacallEN11QMetaObject4CallEiPPv(
    QTextObject *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTextObject::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QTextObject2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTextObject::tr(s, c, n));
}

//  QTextObject::QTextObject(QTextDocument *doc)
extern "C" Q_DECL_EXPORT
QTextObject *ritual_ZN11QTextObjectC1EP13QTextDocument(QTextDocument *doc) {
  return new CuteQTextObject(doc);
}

//  QTextObject::~QTextObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextObjectD1Ev(QTextObject *self) {
  delete self;
}

//  void QTextObject::setFormat(const QTextFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextObject9setFormatERK11QTextFormat(
    QTextObject *self,
    const QTextFormat *format) {
  self->setFormat(*format);
}

//  QTextFormat QTextObject::format() const
extern "C" Q_DECL_EXPORT
QTextFormat *ritual_ZNK11QTextObject6formatEv(const QTextObject *self) {
  return new QTextFormat(self->format());
}

//  int QTextObject::formatIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QTextObject11formatIndexEv(const QTextObject *self) {
  return self->formatIndex();
}

//  QTextDocument *QTextObject::document() const
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_ZNK11QTextObject8documentEv(const QTextObject *self) {
  return self->document();
}

//  int QTextObject::objectIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QTextObject11objectIndexEv(const QTextObject *self) {
  return self->objectIndex();
}

//  QTextObject::QTextObject(QTextObjectPrivate &p, QTextDocument *doc)
extern "C" Q_DECL_EXPORT
QTextObject *ritual_ZN11QTextObjectC1ER18QTextObjectPrivateP13QTextDocument(
    QTextObjectPrivate *p,
    QTextDocument *doc) {
  return new CuteQTextObject(*p, doc);
}

//  QTextObjectPrivate *QTextObject::d_func()
extern "C" Q_DECL_EXPORT
QTextObjectPrivate *ritual_ZN11QTextObject6d_funcEv(QTextObject *self) {
  return self->d_func();
}

//  const QTextObjectPrivate *QTextObject::d_func() const
extern "C" Q_DECL_EXPORT
const QTextObjectPrivate *ritual_ZNK11QTextObject6d_funcEv(
    const QTextObject *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQTextObject, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTextObject(
    QTextObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTextObject *>(self)->take(key, call);
}

//  the method list moc wrote for QTextObject, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTextObject() {
  return &QTextObject::staticMetaObject;
}

//  Added by hand on 2026-11-30: the rituals of QMap<int, QTextObject *>,
//  which the cute class calls; written as the generator writes those of
//  other maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<int, QTextObject *>: QMap<int, QTextObject *>()
extern "C" Q_DECL_EXPORT
QMap<int, QTextObject *> *ritual_map_make_QMap_int_QTextObject_ptr() {
  return new QMap<int, QTextObject *>();
}

//  QMap<int, QTextObject *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_QTextObject_ptr(
    QMap<int, QTextObject *> *self,
    int key,
    QTextObject *value) {
  self->insert(key, value);
}

//  QMap<int, QTextObject *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_QTextObject_ptr(
    const QMap<int, QTextObject *> *self) {
  return self->size();
}

//  QMap<int, QTextObject *>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_QTextObject_ptr(
    const QMap<int, QTextObject *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, QTextObject *>: the value at a place
extern "C" Q_DECL_EXPORT
QTextObject *ritual_map_value_QMap_int_QTextObject_ptr(
    const QMap<int, QTextObject *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QMap<int, QTextObject *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_QTextObject_ptr(
    const QMap<int, QTextObject *> *self,
    int key) {
  return self->contains(key);
}

//  QMap<int, QTextObject *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QTextObject *ritual_map_get_QMap_int_QTextObject_ptr(
    const QMap<int, QTextObject *> *self,
    int key) {
  return self->value(key);
}

//  QMap<int, QTextObject *>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_QTextObject_ptr(QMap<int, QTextObject *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QMap<int, QTextObject *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_QTextObject_ptr() {
  return new QMetaType(QMetaType::fromType<QMap<int, QTextObject *>>());
}

//  the QMetaAssociation of QMap<int, QTextObject *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_QTextObject_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<int, QTextObject *>>());
}
