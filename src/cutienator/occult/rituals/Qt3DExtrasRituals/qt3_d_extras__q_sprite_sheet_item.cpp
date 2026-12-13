//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/qspritesheetitem.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DExtras/qspritesheetitem.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A Qt3DExtras::QSpriteSheetItem that Python can take functions over in. Every Qt3DExtras::QSpriteSheetItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QSpriteSheetItemCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QSpriteSheetItemCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteSheetItemCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteSheetItemCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteSheetItemCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteSheetItemCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteSheetItemCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DExtras_QSpriteSheetItem : public Qt3DExtras::QSpriteSheetItem {
public:
  using Qt3DExtras::QSpriteSheetItem::QSpriteSheetItem;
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
      CuteQt3DExtras_QSpriteSheetItemCall0 cuteCall = reinterpret_cast<CuteQt3DExtras_QSpriteSheetItemCall0>(taken[0]);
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
      CuteQt3DExtras_QSpriteSheetItemCall1 cuteCall = reinterpret_cast<CuteQt3DExtras_QSpriteSheetItemCall1>(taken[1]);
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
      CuteQt3DExtras_QSpriteSheetItemCall2 cuteCall = reinterpret_cast<CuteQt3DExtras_QSpriteSheetItemCall2>(taken[2]);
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
      CuteQt3DExtras_QSpriteSheetItemCall3 cuteCall = reinterpret_cast<CuteQt3DExtras_QSpriteSheetItemCall3>(taken[3]);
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
      CuteQt3DExtras_QSpriteSheetItemCall4 cuteCall = reinterpret_cast<CuteQt3DExtras_QSpriteSheetItemCall4>(taken[4]);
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
      CuteQt3DExtras_QSpriteSheetItemCall5 cuteCall = reinterpret_cast<CuteQt3DExtras_QSpriteSheetItemCall5>(taken[5]);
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
      CuteQt3DExtras_QSpriteSheetItemCall6 cuteCall = reinterpret_cast<CuteQt3DExtras_QSpriteSheetItemCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DExtras::QSpriteSheetItem::metaObject();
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
    return Qt3DExtras::QSpriteSheetItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DExtras::QSpriteSheetItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DExtras16QSpriteSheetItem10metaObjectEv(
    const Qt3DExtras::QSpriteSheetItem *self) {
  return self->metaObject();
}

//  void *Qt3DExtras::QSpriteSheetItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DExtras16QSpriteSheetItem11qt_metacastEPKc(
    Qt3DExtras::QSpriteSheetItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DExtras::QSpriteSheetItem::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DExtras16QSpriteSheetItem11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DExtras::QSpriteSheetItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DExtras::QSpriteSheetItem::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DExtras16QSpriteSheetItem2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DExtras::QSpriteSheetItem::tr(s, c, n));
}

//  Qt3DExtras::QSpriteSheetItem::QSpriteSheetItem(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QSpriteSheetItem *ritual_ZN10Qt3DExtras16QSpriteSheetItemC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DExtras_QSpriteSheetItem(parent);
}

//  int Qt3DExtras::QSpriteSheetItem::x() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras16QSpriteSheetItem1xEv(
    const Qt3DExtras::QSpriteSheetItem *self) {
  return self->x();
}

//  int Qt3DExtras::QSpriteSheetItem::y() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras16QSpriteSheetItem1yEv(
    const Qt3DExtras::QSpriteSheetItem *self) {
  return self->y();
}

//  int Qt3DExtras::QSpriteSheetItem::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras16QSpriteSheetItem5widthEv(
    const Qt3DExtras::QSpriteSheetItem *self) {
  return self->width();
}

//  int Qt3DExtras::QSpriteSheetItem::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras16QSpriteSheetItem6heightEv(
    const Qt3DExtras::QSpriteSheetItem *self) {
  return self->height();
}

//  void Qt3DExtras::QSpriteSheetItem::setX(int x)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras16QSpriteSheetItem4setXEi(
    Qt3DExtras::QSpriteSheetItem *self,
    int x) {
  self->setX(x);
}

//  void Qt3DExtras::QSpriteSheetItem::setY(int y)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras16QSpriteSheetItem4setYEi(
    Qt3DExtras::QSpriteSheetItem *self,
    int y) {
  self->setY(y);
}

//  void Qt3DExtras::QSpriteSheetItem::setWidth(int width)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras16QSpriteSheetItem8setWidthEi(
    Qt3DExtras::QSpriteSheetItem *self,
    int width) {
  self->setWidth(width);
}

//  void Qt3DExtras::QSpriteSheetItem::setHeight(int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras16QSpriteSheetItem9setHeightEi(
    Qt3DExtras::QSpriteSheetItem *self,
    int height) {
  self->setHeight(height);
}

//  void Qt3DExtras::QSpriteSheetItem::xChanged(int x)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras16QSpriteSheetItem8xChangedEi(
    Qt3DExtras::QSpriteSheetItem *self,
    int x) {
  self->xChanged(x);
}

//  void Qt3DExtras::QSpriteSheetItem::yChanged(int y)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras16QSpriteSheetItem8yChangedEi(
    Qt3DExtras::QSpriteSheetItem *self,
    int y) {
  self->yChanged(y);
}

//  void Qt3DExtras::QSpriteSheetItem::widthChanged(int width)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras16QSpriteSheetItem12widthChangedEi(
    Qt3DExtras::QSpriteSheetItem *self,
    int width) {
  self->widthChanged(width);
}

//  void Qt3DExtras::QSpriteSheetItem::heightChanged(int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras16QSpriteSheetItem13heightChangedEi(
    Qt3DExtras::QSpriteSheetItem *self,
    int height) {
  self->heightChanged(height);
}

//  a Python function taken by a CuteQt3DExtras_QSpriteSheetItem, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QSpriteSheetItem(
    Qt3DExtras::QSpriteSheetItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QSpriteSheetItem *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DExtras::QSpriteSheetItem, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DExtras_QSpriteSheetItem() {
  return &Qt3DExtras::QSpriteSheetItem::staticMetaObject;
}

//  QList<Qt3DExtras::QSpriteSheetItem *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DExtras::QSpriteSheetItem *> *ritual_list_make_Qt3DExtras__QSpriteSheetItem_ptr() {
  return new QList<Qt3DExtras::QSpriteSheetItem *>();
}

//  void QList<Qt3DExtras::QSpriteSheetItem *>::append(const
//      Qt3DExtras::QSpriteSheetItem * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DExtras__QSpriteSheetItem_ptr(
    QList<Qt3DExtras::QSpriteSheetItem *> *self,
    Qt3DExtras::QSpriteSheetItem *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DExtras::QSpriteSheetItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DExtras__QSpriteSheetItem_ptr(
    const QList<Qt3DExtras::QSpriteSheetItem *> *self) {
  return self->size();
}

//  const Qt3DExtras::QSpriteSheetItem * &QList<Qt3DExtras::QSpriteSheetItem
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DExtras::QSpriteSheetItem *ritual_list_at_Qt3DExtras__QSpriteSheetItem_ptr(
    const QList<Qt3DExtras::QSpriteSheetItem *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DExtras::QSpriteSheetItem *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DExtras__QSpriteSheetItem_ptr(
    QList<Qt3DExtras::QSpriteSheetItem *> *self) {
  delete self;
}

//  the QMetaType of QList<Qt3DExtras::QSpriteSheetItem *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DExtras__QSpriteSheetItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DExtras::QSpriteSheetItem *>>());
}

//  the QMetaSequence of QList<Qt3DExtras::QSpriteSheetItem *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DExtras__QSpriteSheetItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DExtras::QSpriteSheetItem *>>());
}
