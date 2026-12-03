//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/qspritegrid.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DExtras/qspritegrid.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DExtras::QSpriteGrid that Python can take functions over in. Every Qt3DExtras::QSpriteGrid
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QSpriteGridCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QSpriteGridCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteGridCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteGridCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteGridCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteGridCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QSpriteGridCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DExtras_QSpriteGrid : public Qt3DExtras::QSpriteGrid {
public:
  using Qt3DExtras::QSpriteGrid::QSpriteGrid;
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
      CuteQt3DExtras_QSpriteGridCall0 call = reinterpret_cast<CuteQt3DExtras_QSpriteGridCall0>(taken[0]);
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
      CuteQt3DExtras_QSpriteGridCall1 call = reinterpret_cast<CuteQt3DExtras_QSpriteGridCall1>(taken[1]);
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
      CuteQt3DExtras_QSpriteGridCall2 call = reinterpret_cast<CuteQt3DExtras_QSpriteGridCall2>(taken[2]);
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
      CuteQt3DExtras_QSpriteGridCall3 call = reinterpret_cast<CuteQt3DExtras_QSpriteGridCall3>(taken[3]);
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
      CuteQt3DExtras_QSpriteGridCall4 call = reinterpret_cast<CuteQt3DExtras_QSpriteGridCall4>(taken[4]);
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
      CuteQt3DExtras_QSpriteGridCall5 call = reinterpret_cast<CuteQt3DExtras_QSpriteGridCall5>(taken[5]);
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
      CuteQt3DExtras_QSpriteGridCall6 call = reinterpret_cast<CuteQt3DExtras_QSpriteGridCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DExtras::QSpriteGrid::metaObject();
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
    return Qt3DExtras::QSpriteGrid::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DExtras::QSpriteGrid::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DExtras11QSpriteGrid10metaObjectEv(
    const Qt3DExtras::QSpriteGrid *self) {
  return self->metaObject();
}

//  void *Qt3DExtras::QSpriteGrid::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DExtras11QSpriteGrid11qt_metacastEPKc(
    Qt3DExtras::QSpriteGrid *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DExtras::QSpriteGrid::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DExtras11QSpriteGrid11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DExtras::QSpriteGrid *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DExtras::QSpriteGrid::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DExtras11QSpriteGrid2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DExtras::QSpriteGrid::tr(s, c, n));
}

//  Qt3DExtras::QSpriteGrid::QSpriteGrid(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QSpriteGrid *ritual_ZN10Qt3DExtras11QSpriteGridC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DExtras_QSpriteGrid(parent);
}

//  Qt3DExtras::QSpriteGrid::~QSpriteGrid()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras11QSpriteGridD1Ev(Qt3DExtras::QSpriteGrid *self) {
  delete self;
}

//  int Qt3DExtras::QSpriteGrid::rows() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras11QSpriteGrid4rowsEv(
    const Qt3DExtras::QSpriteGrid *self) {
  return self->rows();
}

//  int Qt3DExtras::QSpriteGrid::columns() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras11QSpriteGrid7columnsEv(
    const Qt3DExtras::QSpriteGrid *self) {
  return self->columns();
}

//  void Qt3DExtras::QSpriteGrid::setRows(int rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras11QSpriteGrid7setRowsEi(
    Qt3DExtras::QSpriteGrid *self,
    int rows) {
  self->setRows(rows);
}

//  void Qt3DExtras::QSpriteGrid::setColumns(int columns)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras11QSpriteGrid10setColumnsEi(
    Qt3DExtras::QSpriteGrid *self,
    int columns) {
  self->setColumns(columns);
}

//  void Qt3DExtras::QSpriteGrid::rowsChanged(int rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras11QSpriteGrid11rowsChangedEi(
    Qt3DExtras::QSpriteGrid *self,
    int rows) {
  self->rowsChanged(rows);
}

//  void Qt3DExtras::QSpriteGrid::columnsChanged(int columns)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras11QSpriteGrid14columnsChangedEi(
    Qt3DExtras::QSpriteGrid *self,
    int columns) {
  self->columnsChanged(columns);
}

//  QSpriteGridPrivate *Qt3DExtras::QSpriteGrid::d_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QSpriteGridPrivate *ritual_ZN10Qt3DExtras11QSpriteGrid6d_funcEv(
    Qt3DExtras::QSpriteGrid *self) {
  return self->d_func();
}

//  const QSpriteGridPrivate *Qt3DExtras::QSpriteGrid::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QSpriteGridPrivate *ritual_ZNK10Qt3DExtras11QSpriteGrid6d_funcEv(
    const Qt3DExtras::QSpriteGrid *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DExtras_QSpriteGrid, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QSpriteGrid(
    Qt3DExtras::QSpriteGrid *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QSpriteGrid *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DExtras::QSpriteGrid, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DExtras_QSpriteGrid() {
  return &Qt3DExtras::QSpriteGrid::staticMetaObject;
}
