//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_membersheet_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_membersheet_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QDesignerMemberSheet that Python can take functions over in. Every QDesignerMemberSheet
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQDesignerMemberSheetCall0)(const void *, const QString *, int *);
typedef int (*CuteQDesignerMemberSheetCall1)(const void *, int *);
typedef QString * (*CuteQDesignerMemberSheetCall2)(const void *, int, int *);
typedef QString * (*CuteQDesignerMemberSheetCall3)(const void *, int, int *);
typedef void (*CuteQDesignerMemberSheetCall4)(const void *, int, const QString *, int *);
typedef bool (*CuteQDesignerMemberSheetCall5)(const void *, int, int *);
typedef void (*CuteQDesignerMemberSheetCall6)(const void *, int, bool, int *);
typedef bool (*CuteQDesignerMemberSheetCall7)(const void *, int, int *);
typedef bool (*CuteQDesignerMemberSheetCall8)(const void *, int, int *);
typedef bool (*CuteQDesignerMemberSheetCall9)(const void *, int, int *);
typedef QString * (*CuteQDesignerMemberSheetCall10)(const void *, int, int *);
typedef QString * (*CuteQDesignerMemberSheetCall11)(const void *, int, int *);
typedef const QList<QByteArray> * (*CuteQDesignerMemberSheetCall12)(const void *, int, int *);
typedef const QList<QByteArray> * (*CuteQDesignerMemberSheetCall13)(const void *, int, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerMemberSheetCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDesignerMemberSheetCall15)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetCall16)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetCall17)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDesignerMemberSheetCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDesignerMemberSheet : public QDesignerMemberSheet {
public:
  using QDesignerMemberSheet::QDesignerMemberSheet;
  void *taken[21] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension7indexOfERK7QString")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension5countEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension10memberNameEi")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension11memberGroupEi")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerMemberSheetExtension14setMemberGroupEiRK7QString")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension9isVisibleEi")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29QDesignerMemberSheetExtension10setVisibleEib")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension8isSignalEi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension6isSlotEi")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension19inheritedFromWidgetEi")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension15declaredInClassEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension9signatureEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension14parameterTypesEi")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29QDesignerMemberSheetExtension14parameterNamesEi")) {
      taken[13] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  int QDesignerMemberSheet::indexOf(const QString &name) const
  int indexOf(const QString &name) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall0 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerMemberSheet::indexOf(name);
  }

  //  int QDesignerMemberSheet::count() const
  int count() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall1 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerMemberSheet::count();
  }

  //  QString QDesignerMemberSheet::memberName(int index) const
  QString memberName(int index) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall2 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall2>(taken[2]);
      QString * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QDesignerMemberSheet::memberName(index);
  }

  //  QString QDesignerMemberSheet::memberGroup(int index) const
  QString memberGroup(int index) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall3 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall3>(taken[3]);
      QString * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QDesignerMemberSheet::memberGroup(index);
  }

  //  void QDesignerMemberSheet::setMemberGroup(int index, const QString
  //      &group)
  void setMemberGroup(int index, const QString &group) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall4 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall4>(taken[4]);
      cuteCall(this, index, &group, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerMemberSheet::setMemberGroup(index, group);
  }

  //  bool QDesignerMemberSheet::isVisible(int index) const
  bool isVisible(int index) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall5 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerMemberSheet::isVisible(index);
  }

  //  void QDesignerMemberSheet::setVisible(int index, bool b)
  void setVisible(int index, bool b) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall6 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall6>(taken[6]);
      cuteCall(this, index, b, &cuteHandled);
      if (cuteHandled) return;
    }
    QDesignerMemberSheet::setVisible(index, b);
  }

  //  bool QDesignerMemberSheet::isSignal(int index) const
  bool isSignal(int index) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall7 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerMemberSheet::isSignal(index);
  }

  //  bool QDesignerMemberSheet::isSlot(int index) const
  bool isSlot(int index) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall8 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerMemberSheet::isSlot(index);
  }

  //  bool QDesignerMemberSheet::inheritedFromWidget(int index) const
  bool inheritedFromWidget(int index) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall9 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDesignerMemberSheet::inheritedFromWidget(index);
  }

  //  QString QDesignerMemberSheet::declaredInClass(int index) const
  QString declaredInClass(int index) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall10 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall10>(taken[10]);
      QString * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QDesignerMemberSheet::declaredInClass(index);
  }

  //  QString QDesignerMemberSheet::signature(int index) const
  QString signature(int index) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall11 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall11>(taken[11]);
      QString * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QDesignerMemberSheet::signature(index);
  }

  //  QList<QByteArray> QDesignerMemberSheet::parameterTypes(int index)
  //      const
  QList<QByteArray> parameterTypes(int index) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall12 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall12>(taken[12]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDesignerMemberSheet::parameterTypes(index);
  }

  //  QList<QByteArray> QDesignerMemberSheet::parameterNames(int index)
  //      const
  QList<QByteArray> parameterNames(int index) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall13 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall13>(taken[13]);
      const QList<QByteArray> * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDesignerMemberSheet::parameterNames(index);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall14 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall15 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall16 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall17 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall18 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall19 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall19>(taken[19]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDesignerMemberSheetCall20 cuteCall = reinterpret_cast<CuteQDesignerMemberSheetCall20>(taken[20]);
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
    return cuteClassMeta ? cuteClassMeta : QDesignerMemberSheet::metaObject();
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
    return QDesignerMemberSheet::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDesignerMemberSheet::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QDesignerMemberSheet10metaObjectEv(
    const QDesignerMemberSheet *self) {
  return self->metaObject();
}

//  void *QDesignerMemberSheet::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QDesignerMemberSheet11qt_metacastEPKc(
    QDesignerMemberSheet *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDesignerMemberSheet::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QDesignerMemberSheet11qt_metacallEN11QMetaObject4CallEiPPv(
    QDesignerMemberSheet *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDesignerMemberSheet::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QDesignerMemberSheet2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDesignerMemberSheet::tr(s, c, n));
}

//  QDesignerMemberSheet::QDesignerMemberSheet(QObject *object, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QDesignerMemberSheet *ritual_ZN20QDesignerMemberSheetC1EP7QObjectS1_(
    QObject *object,
    QObject *parent) {
  return new CuteQDesignerMemberSheet(object, parent);
}

//  QDesignerMemberSheet::~QDesignerMemberSheet()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerMemberSheetD1Ev(QDesignerMemberSheet *self) {
  delete self;
}

//  int QDesignerMemberSheet::indexOf(const QString &name) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QDesignerMemberSheet7indexOfERK7QString(
    const QDesignerMemberSheet *self,
    const QString *name) {
  return self->indexOf(*name);
}

//  int QDesignerMemberSheet::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QDesignerMemberSheet5countEv(
    const QDesignerMemberSheet *self) {
  return self->count();
}

//  QString QDesignerMemberSheet::memberName(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QDesignerMemberSheet10memberNameEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QString(self->memberName(index));
}

//  QString QDesignerMemberSheet::memberGroup(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QDesignerMemberSheet11memberGroupEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QString(self->memberGroup(index));
}

//  void QDesignerMemberSheet::setMemberGroup(int index, const QString
//      &group)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerMemberSheet14setMemberGroupEiRK7QString(
    QDesignerMemberSheet *self,
    int index,
    const QString *group) {
  self->setMemberGroup(index, *group);
}

//  bool QDesignerMemberSheet::isVisible(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QDesignerMemberSheet9isVisibleEi(
    const QDesignerMemberSheet *self,
    int index) {
  return self->isVisible(index);
}

//  void QDesignerMemberSheet::setVisible(int index, bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDesignerMemberSheet10setVisibleEib(
    QDesignerMemberSheet *self,
    int index,
    bool b) {
  self->setVisible(index, b);
}

//  bool QDesignerMemberSheet::isSignal(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QDesignerMemberSheet8isSignalEi(
    const QDesignerMemberSheet *self,
    int index) {
  return self->isSignal(index);
}

//  bool QDesignerMemberSheet::isSlot(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QDesignerMemberSheet6isSlotEi(
    const QDesignerMemberSheet *self,
    int index) {
  return self->isSlot(index);
}

//  bool QDesignerMemberSheet::inheritedFromWidget(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QDesignerMemberSheet19inheritedFromWidgetEi(
    const QDesignerMemberSheet *self,
    int index) {
  return self->inheritedFromWidget(index);
}

//  bool QDesignerMemberSheet::signalMatchesSlot(const QString &signal, const
//      QString &slot)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QDesignerMemberSheet17signalMatchesSlotERK7QStringS2_(
    const QString *signal,
    const QString *slot) {
  return QDesignerMemberSheet::signalMatchesSlot(*signal, *slot);
}

//  QString QDesignerMemberSheet::declaredInClass(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QDesignerMemberSheet15declaredInClassEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QString(self->declaredInClass(index));
}

//  QString QDesignerMemberSheet::signature(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QDesignerMemberSheet9signatureEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QString(self->signature(index));
}

//  QList<QByteArray> QDesignerMemberSheet::parameterTypes(int index) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK20QDesignerMemberSheet14parameterTypesEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QList<QByteArray>(self->parameterTypes(index));
}

//  QList<QByteArray> QDesignerMemberSheet::parameterNames(int index) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZNK20QDesignerMemberSheet14parameterNamesEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QList<QByteArray>(self->parameterNames(index));
}

//  QDesignerMemberSheet as the QDesignerMemberSheetExtension it is built on
extern "C" Q_DECL_EXPORT
QDesignerMemberSheetExtension *ritual_cast_QDesignerMemberSheet_QDesignerMemberSheetExtension(
    QDesignerMemberSheet *self) {
  return static_cast<QDesignerMemberSheetExtension *>(self);
}

//  a Python function taken by a CuteQDesignerMemberSheet, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerMemberSheet(
    QDesignerMemberSheet *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerMemberSheet *>(self)->take(key, call);
}

//  the method list moc wrote for QDesignerMemberSheet, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDesignerMemberSheet() {
  return &QDesignerMemberSheet::staticMetaObject;
}

//  int QDesignerMemberSheet::indexOf(const QString &name) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QDesignerMemberSheet7indexOfERK7QString(
    const QDesignerMemberSheet *self,
    const QString *name) {
  return self->QDesignerMemberSheet::indexOf(*name);
}

//  int QDesignerMemberSheet::count() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QDesignerMemberSheet5countEv(
    const QDesignerMemberSheet *self) {
  return self->QDesignerMemberSheet::count();
}

//  QString QDesignerMemberSheet::memberName(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK20QDesignerMemberSheet10memberNameEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QString(self->QDesignerMemberSheet::memberName(index));
}

//  QString QDesignerMemberSheet::memberGroup(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK20QDesignerMemberSheet11memberGroupEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QString(self->QDesignerMemberSheet::memberGroup(index));
}

//  void QDesignerMemberSheet::setMemberGroup(int index, const QString
//      &group)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerMemberSheet14setMemberGroupEiRK7QString(
    QDesignerMemberSheet *self,
    int index,
    const QString *group) {
  self->QDesignerMemberSheet::setMemberGroup(index, *group);
}

//  bool QDesignerMemberSheet::isVisible(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20QDesignerMemberSheet9isVisibleEi(
    const QDesignerMemberSheet *self,
    int index) {
  return self->QDesignerMemberSheet::isVisible(index);
}

//  void QDesignerMemberSheet::setVisible(int index, bool b)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDesignerMemberSheet10setVisibleEib(
    QDesignerMemberSheet *self,
    int index,
    bool b) {
  self->QDesignerMemberSheet::setVisible(index, b);
}

//  bool QDesignerMemberSheet::isSignal(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20QDesignerMemberSheet8isSignalEi(
    const QDesignerMemberSheet *self,
    int index) {
  return self->QDesignerMemberSheet::isSignal(index);
}

//  bool QDesignerMemberSheet::isSlot(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20QDesignerMemberSheet6isSlotEi(
    const QDesignerMemberSheet *self,
    int index) {
  return self->QDesignerMemberSheet::isSlot(index);
}

//  bool QDesignerMemberSheet::inheritedFromWidget(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20QDesignerMemberSheet19inheritedFromWidgetEi(
    const QDesignerMemberSheet *self,
    int index) {
  return self->QDesignerMemberSheet::inheritedFromWidget(index);
}

//  QString QDesignerMemberSheet::declaredInClass(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK20QDesignerMemberSheet15declaredInClassEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QString(self->QDesignerMemberSheet::declaredInClass(index));
}

//  QString QDesignerMemberSheet::signature(int index) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK20QDesignerMemberSheet9signatureEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QString(self->QDesignerMemberSheet::signature(index));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QDesignerMemberSheetPrivate *
//      QDesignerMemberSheet::d
extern "C" Q_DECL_EXPORT
QDesignerMemberSheetPrivate *ritual_get_20QDesignerMemberSheet1d(
    QDesignerMemberSheet *self) {
  return self->d;
}

//  writes the data member QDesignerMemberSheetPrivate *
//      QDesignerMemberSheet::d
extern "C" Q_DECL_EXPORT
void ritual_set_20QDesignerMemberSheet1d(
    QDesignerMemberSheet *self,
    QDesignerMemberSheetPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QByteArray> QDesignerMemberSheet::parameterTypes(int index) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_own_ZNK20QDesignerMemberSheet14parameterTypesEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QList<QByteArray>(
      self->QDesignerMemberSheet::parameterTypes(
          index));
}

//  QList<QByteArray> QDesignerMemberSheet::parameterNames(int index) const
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_own_ZNK20QDesignerMemberSheet14parameterNamesEi(
    const QDesignerMemberSheet *self,
    int index) {
  return new QList<QByteArray>(
      self->QDesignerMemberSheet::parameterNames(
          index));
}
