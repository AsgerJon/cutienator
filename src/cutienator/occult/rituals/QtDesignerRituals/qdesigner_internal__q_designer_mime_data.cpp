//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_dnditem_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_dnditem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtDesigner/abstractdnditem.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A qdesigner_internal::QDesignerMimeData that Python can take functions over in. Every qdesigner_internal::QDesignerMimeData
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*Cuteqdesigner_internal_QDesignerMimeDataCall0)(const void *, const QString *, int *);
typedef const QList<QString> * (*Cuteqdesigner_internal_QDesignerMimeDataCall1)(const void *, int *);
typedef const QVariant * (*Cuteqdesigner_internal_QDesignerMimeDataCall2)(const void *, const QString *, const QMetaType *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_QDesignerMimeDataCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_QDesignerMimeDataCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerMimeDataCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerMimeDataCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerMimeDataCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerMimeDataCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_QDesignerMimeDataCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_QDesignerMimeData : public qdesigner_internal::QDesignerMimeData {
public:
  using qdesigner_internal::QDesignerMimeData::QDesignerMimeData;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK9QMimeData9hasFormatERK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QMimeData7formatsEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QMimeData12retrieveDataERK7QString9QMetaType")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QMimeData::hasFormat(const QString &mimetype) const
  bool hasFormat(const QString &mimetype) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall0 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &mimetype, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QMimeData::hasFormat(mimetype);
  }

  //  QStringList QMimeData::formats() const
  QStringList formats() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall1 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall1>(taken[1]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QMimeData::formats();
  }

  //  QVariant QMimeData::retrieveData(const QString &mimetype, QMetaType
  //      preferredType) const
  QVariant retrieveData(
      const QString &mimetype,
      QMetaType preferredType) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall2 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &mimetype, &preferredType, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QMimeData::retrieveData(mimetype, preferredType);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall3 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall4 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall5 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall6 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall7 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall8 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      Cuteqdesigner_internal_QDesignerMimeDataCall9 cuteCall = reinterpret_cast<Cuteqdesigner_internal_QDesignerMimeDataCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::QDesignerMimeData::metaObject();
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
    return qdesigner_internal::QDesignerMimeData::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *qdesigner_internal::QDesignerMimeData::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal17QDesignerMimeData10metaObjectEv(
    const qdesigner_internal::QDesignerMimeData *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::QDesignerMimeData::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal17QDesignerMimeData11qt_metacastEPKc(
    qdesigner_internal::QDesignerMimeData *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::QDesignerMimeData::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal17QDesignerMimeData11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::QDesignerMimeData *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::QDesignerMimeData::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal17QDesignerMimeData2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::QDesignerMimeData::tr(s, c, n));
}

//  qdesigner_internal::QDesignerMimeData::~QDesignerMimeData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerMimeDataD1Ev(
    qdesigner_internal::QDesignerMimeData *self) {
  delete self;
}

//  const QDesignerDnDItems &qdesigner_internal::QDesignerMimeData::items()
//      const
extern "C" Q_DECL_EXPORT
QList<QDesignerDnDItemInterface *> *ritual_ZNK18qdesigner_internal17QDesignerMimeData5itemsEv(
    const qdesigner_internal::QDesignerMimeData *self) {
  return new QList<QDesignerDnDItemInterface *>(self->items());
}

//  Qt::DropAction qdesigner_internal::QDesignerMimeData::execDrag(const
//      QDesignerDnDItems &items, QWidget *dragSource)
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_ZN18qdesigner_internal17QDesignerMimeData8execDragERK5QListIP25QDesignerDnDItemInterfaceEP7QWidget(
    const QList<QDesignerDnDItemInterface *> *items,
    QWidget *dragSource) {
  return qdesigner_internal::QDesignerMimeData::execDrag(*items, dragSource);
}

//  QPoint qdesigner_internal::QDesignerMimeData::hotSpot() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK18qdesigner_internal17QDesignerMimeData7hotSpotEv(
    const qdesigner_internal::QDesignerMimeData *self) {
  return new QPoint(self->hotSpot());
}

//  void qdesigner_internal::QDesignerMimeData::moveDecoration(const QPoint
//      &globalPos) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal17QDesignerMimeData14moveDecorationERK6QPoint(
    const qdesigner_internal::QDesignerMimeData *self,
    const QPoint *globalPos) {
  self->moveDecoration(*globalPos);
}

//  void qdesigner_internal::QDesignerMimeData::removeMovedWidgetsFromSourceF
//      orm(const QDesignerDnDItems &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerMimeData32removeMovedWidgetsFromSourceFormERK5QListIP25QDesignerDnDItemInterfaceE(
    const QList<QDesignerDnDItemInterface *> *items) {
  qdesigner_internal::QDesignerMimeData::removeMovedWidgetsFromSourceForm(
      *items);
}

//  void qdesigner_internal::QDesignerMimeData::acceptEvent(QDropEvent *e)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal17QDesignerMimeData11acceptEventEP10QDropEvent(
    const qdesigner_internal::QDesignerMimeData *self,
    QDropEvent *e) {
  self->acceptEvent(e);
}

//  void qdesigner_internal::QDesignerMimeData::acceptEventWithAction(Qt::Dro
//      pAction desiredAction, QDropEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerMimeData21acceptEventWithActionEN2Qt10DropActionEP10QDropEvent(
    Qt::DropAction desiredAction,
    QDropEvent *e) {
  qdesigner_internal::QDesignerMimeData::acceptEventWithAction(
      desiredAction,
      e);
}

//  qdesigner_internal::QDesignerMimeData::QDesignerMimeData(const
//      QDesignerDnDItems &items, QDrag *drag)
extern "C" Q_DECL_EXPORT
qdesigner_internal::QDesignerMimeData *ritual_ZN18qdesigner_internal17QDesignerMimeDataC1ERK5QListIP25QDesignerDnDItemInterfaceEP5QDrag(
    const QList<QDesignerDnDItemInterface *> *items,
    QDrag *drag) {
  return new Cuteqdesigner_internal_QDesignerMimeData(*items, drag);
}

//  Qt::DropAction
//      qdesigner_internal::QDesignerMimeData::proposedDropAction() const
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_ZNK18qdesigner_internal17QDesignerMimeData18proposedDropActionEv(
    const qdesigner_internal::QDesignerMimeData *self) {
  return self->proposedDropAction();
}

//  void qdesigner_internal::QDesignerMimeData::setImageTransparency(QImage
//      &image, int alpha)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal17QDesignerMimeData20setImageTransparencyER6QImagei(
    QImage *image,
    int alpha) {
  qdesigner_internal::QDesignerMimeData::setImageTransparency(*image, alpha);
}

//  a Python function taken by a Cuteqdesigner_internal_QDesignerMimeData,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_QDesignerMimeData(
    qdesigner_internal::QDesignerMimeData *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_QDesignerMimeData *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::QDesignerMimeData, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_QDesignerMimeData() {
  return &qdesigner_internal::QDesignerMimeData::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QDesignerDnDItems
//      qdesigner_internal::QDesignerMimeData::m_items
extern "C" Q_DECL_EXPORT
QList<QDesignerDnDItemInterface *> *ritual_get_18qdesigner_internal17QDesignerMimeData7m_items(
    qdesigner_internal::QDesignerMimeData *self) {
  return new QList<QDesignerDnDItemInterface *>(self->m_items);
}

//  reads the data member QPoint
//      qdesigner_internal::QDesignerMimeData::m_globalStartPos
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal17QDesignerMimeData16m_globalStartPos(
    qdesigner_internal::QDesignerMimeData *self) {
  return &self->m_globalStartPos;
}

//  writes the data member QPoint
//      qdesigner_internal::QDesignerMimeData::m_globalStartPos
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal17QDesignerMimeData16m_globalStartPos(
    qdesigner_internal::QDesignerMimeData *self,
    const QPoint *value) {
  self->m_globalStartPos = *value;
}

//  reads the data member QPoint
//      qdesigner_internal::QDesignerMimeData::m_hotSpot
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal17QDesignerMimeData9m_hotSpot(
    qdesigner_internal::QDesignerMimeData *self) {
  return &self->m_hotSpot;
}

//  writes the data member QPoint
//      qdesigner_internal::QDesignerMimeData::m_hotSpot
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal17QDesignerMimeData9m_hotSpot(
    qdesigner_internal::QDesignerMimeData *self,
    const QPoint *value) {
  self->m_hotSpot = *value;
}
