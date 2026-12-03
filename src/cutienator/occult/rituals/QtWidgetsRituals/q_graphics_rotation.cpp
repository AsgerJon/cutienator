//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicstransform.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicstransform.h>
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QGraphicsRotation that Python can take functions over in. Every QGraphicsRotation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsRotationCall0)(const void *, QMatrix4x4 *, int *);
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsRotationCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGraphicsRotationCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsRotationCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsRotationCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsRotationCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsRotationCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGraphicsRotationCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGraphicsRotation : public QGraphicsRotation {
public:
  using QGraphicsRotation::QGraphicsRotation;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK18QGraphicsTransform7applyToEP10QMatrix4x4")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  void QGraphicsRotation::applyTo(QMatrix4x4 *matrix) const
  void applyTo(QMatrix4x4 *matrix) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQGraphicsRotationCall0 call = reinterpret_cast<CuteQGraphicsRotationCall0>(taken[0]);
      call(this, matrix, &handled);
      if (handled) return;
    }
    QGraphicsRotation::applyTo(matrix);
  }
#endif  // QT_CONFIG(graphicsview)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGraphicsRotationCall1 call = reinterpret_cast<CuteQGraphicsRotationCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQGraphicsRotationCall2 call = reinterpret_cast<CuteQGraphicsRotationCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQGraphicsRotationCall3 call = reinterpret_cast<CuteQGraphicsRotationCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQGraphicsRotationCall4 call = reinterpret_cast<CuteQGraphicsRotationCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQGraphicsRotationCall5 call = reinterpret_cast<CuteQGraphicsRotationCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQGraphicsRotationCall6 call = reinterpret_cast<CuteQGraphicsRotationCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQGraphicsRotationCall7 call = reinterpret_cast<CuteQGraphicsRotationCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QGraphicsRotation::metaObject();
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
    return QGraphicsRotation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGraphicsRotation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QGraphicsRotation10metaObjectEv(
    const QGraphicsRotation *self) {
  return self->metaObject();
}

//  void *QGraphicsRotation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QGraphicsRotation11qt_metacastEPKc(
    QGraphicsRotation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGraphicsRotation::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QGraphicsRotation11qt_metacallEN11QMetaObject4CallEiPPv(
    QGraphicsRotation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGraphicsRotation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QGraphicsRotation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGraphicsRotation::tr(s, c, n));
}

//  QGraphicsRotation::QGraphicsRotation(QObject *parent)
extern "C" Q_DECL_EXPORT
QGraphicsRotation *ritual_ZN17QGraphicsRotationC1EP7QObject(
    QObject *parent) {
  return new CuteQGraphicsRotation(parent);
}

//  QGraphicsRotation::~QGraphicsRotation()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsRotationD1Ev(QGraphicsRotation *self) {
  delete self;
}

//  QVector3D QGraphicsRotation::origin() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17QGraphicsRotation6originEv(
    const QGraphicsRotation *self) {
  return new QVector3D(self->origin());
}

//  void QGraphicsRotation::setOrigin(const QVector3D &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsRotation9setOriginERK9QVector3D(
    QGraphicsRotation *self,
    const QVector3D *point) {
  self->setOrigin(*point);
}

//  qreal QGraphicsRotation::angle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QGraphicsRotation5angleEv(const QGraphicsRotation *self) {
  return self->angle();
}

//  void QGraphicsRotation::setAngle(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsRotation8setAngleEd(
    QGraphicsRotation *self,
    qreal a0) {
  self->setAngle(a0);
}

//  QVector3D QGraphicsRotation::axis() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK17QGraphicsRotation4axisEv(
    const QGraphicsRotation *self) {
  return new QVector3D(self->axis());
}

//  void QGraphicsRotation::setAxis(const QVector3D &axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsRotation7setAxisERK9QVector3D(
    QGraphicsRotation *self,
    const QVector3D *axis) {
  self->setAxis(*axis);
}

//  void QGraphicsRotation::setAxis(Qt::Axis axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsRotation7setAxisEN2Qt4AxisE(
    QGraphicsRotation *self,
    Qt::Axis axis) {
  self->setAxis(axis);
}

//  void QGraphicsRotation::applyTo(QMatrix4x4 *matrix) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QGraphicsRotation7applyToEP10QMatrix4x4(
    const QGraphicsRotation *self,
    QMatrix4x4 *matrix) {
  self->applyTo(matrix);
}

//  void QGraphicsRotation::originChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsRotation13originChangedEv(QGraphicsRotation *self) {
  self->originChanged();
}

//  void QGraphicsRotation::angleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsRotation12angleChangedEv(QGraphicsRotation *self) {
  self->angleChanged();
}

//  void QGraphicsRotation::axisChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QGraphicsRotation11axisChangedEv(QGraphicsRotation *self) {
  self->axisChanged();
}

//  QGraphicsRotationPrivate *QGraphicsRotation::d_func()
extern "C" Q_DECL_EXPORT
QGraphicsRotationPrivate *ritual_ZN17QGraphicsRotation6d_funcEv(
    QGraphicsRotation *self) {
  return self->d_func();
}

//  const QGraphicsRotationPrivate *QGraphicsRotation::d_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsRotationPrivate *ritual_ZNK17QGraphicsRotation6d_funcEv(
    const QGraphicsRotation *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGraphicsRotation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsRotation(
    QGraphicsRotation *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsRotation *>(self)->take(key, call);
}

//  the method list moc wrote for QGraphicsRotation, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGraphicsRotation() {
  return &QGraphicsRotation::staticMetaObject;
}

//  void QGraphicsRotation::applyTo(QMatrix4x4 *matrix) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK17QGraphicsRotation7applyToEP10QMatrix4x4(
    const QGraphicsRotation *self,
    QMatrix4x4 *matrix) {
  self->QGraphicsRotation::applyTo(matrix);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
