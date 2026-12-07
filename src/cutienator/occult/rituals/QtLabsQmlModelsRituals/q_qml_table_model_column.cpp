//  Written by dev_tooling.RitualGenerator from the records of
//  QtLabsQmlModels/6.12.0/QtLabsQmlModels/private/qqmltablemodelcolumn_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtLabsQmlModels/qtlabsqmlmodelsexports.h>
#include <QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_table_model)
#if QT_CONFIG(qml_table_model)
#include <QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#include <QtLabsQmlModels/QtLabsQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsQmlModels/private/qqmltablemodelcolumn_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#include <QtQml/qjsvalue.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QHash>
#include <QtCore/QString>

//  A QQmlTableModelColumn that Python can take functions over in. Every QQmlTableModelColumn
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlTableModelColumnCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlTableModelColumnCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlTableModelColumnCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlTableModelColumnCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlTableModelColumnCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlTableModelColumnCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlTableModelColumnCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlTableModelColumn : public QQmlTableModelColumn {
public:
  using QQmlTableModelColumn::QQmlTableModelColumn;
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
      CuteQQmlTableModelColumnCall0 call = reinterpret_cast<CuteQQmlTableModelColumnCall0>(taken[0]);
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
      CuteQQmlTableModelColumnCall1 call = reinterpret_cast<CuteQQmlTableModelColumnCall1>(taken[1]);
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
      CuteQQmlTableModelColumnCall2 call = reinterpret_cast<CuteQQmlTableModelColumnCall2>(taken[2]);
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
      CuteQQmlTableModelColumnCall3 call = reinterpret_cast<CuteQQmlTableModelColumnCall3>(taken[3]);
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
      CuteQQmlTableModelColumnCall4 call = reinterpret_cast<CuteQQmlTableModelColumnCall4>(taken[4]);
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
      CuteQQmlTableModelColumnCall5 call = reinterpret_cast<CuteQQmlTableModelColumnCall5>(taken[5]);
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
      CuteQQmlTableModelColumnCall6 call = reinterpret_cast<CuteQQmlTableModelColumnCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlTableModelColumn::metaObject();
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
    return QQmlTableModelColumn::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlTableModelColumn::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQmlTableModelColumn10metaObjectEv(
    const QQmlTableModelColumn *self) {
  return self->metaObject();
}

//  void *QQmlTableModelColumn::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQmlTableModelColumn11qt_metacastEPKc(
    QQmlTableModelColumn *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlTableModelColumn::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQmlTableModelColumn11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlTableModelColumn *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlTableModelColumn::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQmlTableModelColumn2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlTableModelColumn::tr(s, c, n));
}

//  QQmlTableModelColumn::QQmlTableModelColumn(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlTableModelColumn *ritual_ZN20QQmlTableModelColumnC1EP7QObject(
    QObject *parent) {
  return new CuteQQmlTableModelColumn(parent);
}

//  QQmlTableModelColumn::~QQmlTableModelColumn()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumnD1Ev(QQmlTableModelColumn *self) {
  delete self;
}

//  QJSValue QQmlTableModelColumn::display() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn7displayEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->display());
}

//  void QQmlTableModelColumn::setDisplay(const QJSValue &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn10setDisplayERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setDisplay(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::decoration() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn10decorationEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->decoration());
}

//  void QQmlTableModelColumn::setDecoration(const QJSValue
//      &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn13setDecorationERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setDecoration(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::edit() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn4editEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->edit());
}

//  void QQmlTableModelColumn::setEdit(const QJSValue &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn7setEditERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setEdit(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::toolTip() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn7toolTipEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->toolTip());
}

//  void QQmlTableModelColumn::setToolTip(const QJSValue &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn10setToolTipERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setToolTip(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::statusTip() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn9statusTipEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->statusTip());
}

//  void QQmlTableModelColumn::setStatusTip(const QJSValue &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn12setStatusTipERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setStatusTip(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::whatsThis() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn9whatsThisEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->whatsThis());
}

//  void QQmlTableModelColumn::setWhatsThis(const QJSValue &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn12setWhatsThisERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setWhatsThis(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::font() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn4fontEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->font());
}

//  void QQmlTableModelColumn::setFont(const QJSValue &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn7setFontERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setFont(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::textAlignment() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn13textAlignmentEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->textAlignment());
}

//  void QQmlTableModelColumn::setTextAlignment(const QJSValue
//      &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn16setTextAlignmentERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setTextAlignment(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::background() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn10backgroundEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->background());
}

//  void QQmlTableModelColumn::setBackground(const QJSValue
//      &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn13setBackgroundERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setBackground(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::foreground() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn10foregroundEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->foreground());
}

//  void QQmlTableModelColumn::setForeground(const QJSValue
//      &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn13setForegroundERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setForeground(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::checkState() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn10checkStateEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->checkState());
}

//  void QQmlTableModelColumn::setCheckState(const QJSValue
//      &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn13setCheckStateERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setCheckState(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::accessibleText() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn14accessibleTextEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->accessibleText());
}

//  void QQmlTableModelColumn::setAccessibleText(const QJSValue
//      &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn17setAccessibleTextERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setAccessibleText(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::accessibleDescription() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn21accessibleDescriptionEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->accessibleDescription());
}

//  void QQmlTableModelColumn::setAccessibleDescription(const QJSValue
//      &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn24setAccessibleDescriptionERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setAccessibleDescription(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::sizeHint() const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK20QQmlTableModelColumn8sizeHintEv(
    const QQmlTableModelColumn *self) {
  return new QJSValue(self->sizeHint());
}

//  void QQmlTableModelColumn::setSizeHint(const QJSValue &stringOrFunction)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn11setSizeHintERK8QJSValue(
    QQmlTableModelColumn *self,
    const QJSValue *stringOrFunction) {
  self->setSizeHint(*stringOrFunction);
}

//  QJSValue QQmlTableModelColumn::getterAtRole(const QString &roleName)
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZN20QQmlTableModelColumn12getterAtRoleERK7QString(
    QQmlTableModelColumn *self,
    const QString *roleName) {
  return new QJSValue(self->getterAtRole(*roleName));
}

//  const QHash<QString, QJSValue> QQmlTableModelColumn::getters() const
extern "C" Q_DECL_EXPORT
QHash<QString, QJSValue> *ritual_ZNK20QQmlTableModelColumn7gettersEv(
    const QQmlTableModelColumn *self) {
  return new QHash<QString, QJSValue>(self->getters());
}

//  const QHash<int, QString> QQmlTableModelColumn::supportedRoleNames()
extern "C" Q_DECL_EXPORT
QHash<int, QString> *ritual_ZN20QQmlTableModelColumn18supportedRoleNamesEv() {
  return new QHash<int, QString>(QQmlTableModelColumn::supportedRoleNames());
}

//  void QQmlTableModelColumn::indexChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn12indexChangedEv(
    QQmlTableModelColumn *self) {
  self->indexChanged();
}

//  void QQmlTableModelColumn::displayChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn14displayChangedEv(
    QQmlTableModelColumn *self) {
  self->displayChanged();
}

//  void QQmlTableModelColumn::decorationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn17decorationChangedEv(
    QQmlTableModelColumn *self) {
  self->decorationChanged();
}

//  void QQmlTableModelColumn::editChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn11editChangedEv(
    QQmlTableModelColumn *self) {
  self->editChanged();
}

//  void QQmlTableModelColumn::toolTipChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn14toolTipChangedEv(
    QQmlTableModelColumn *self) {
  self->toolTipChanged();
}

//  void QQmlTableModelColumn::statusTipChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn16statusTipChangedEv(
    QQmlTableModelColumn *self) {
  self->statusTipChanged();
}

//  void QQmlTableModelColumn::whatsThisChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn16whatsThisChangedEv(
    QQmlTableModelColumn *self) {
  self->whatsThisChanged();
}

//  void QQmlTableModelColumn::fontChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn11fontChangedEv(
    QQmlTableModelColumn *self) {
  self->fontChanged();
}

//  void QQmlTableModelColumn::textAlignmentChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn20textAlignmentChangedEv(
    QQmlTableModelColumn *self) {
  self->textAlignmentChanged();
}

//  void QQmlTableModelColumn::backgroundChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn17backgroundChangedEv(
    QQmlTableModelColumn *self) {
  self->backgroundChanged();
}

//  void QQmlTableModelColumn::foregroundChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn17foregroundChangedEv(
    QQmlTableModelColumn *self) {
  self->foregroundChanged();
}

//  void QQmlTableModelColumn::checkStateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn17checkStateChangedEv(
    QQmlTableModelColumn *self) {
  self->checkStateChanged();
}

//  void QQmlTableModelColumn::accessibleTextChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn21accessibleTextChangedEv(
    QQmlTableModelColumn *self) {
  self->accessibleTextChanged();
}

//  void QQmlTableModelColumn::accessibleDescriptionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn28accessibleDescriptionChangedEv(
    QQmlTableModelColumn *self) {
  self->accessibleDescriptionChanged();
}

//  void QQmlTableModelColumn::sizeHintChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlTableModelColumn15sizeHintChangedEv(
    QQmlTableModelColumn *self) {
  self->sizeHintChanged();
}

//  a Python function taken by a CuteQQmlTableModelColumn, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlTableModelColumn(
    QQmlTableModelColumn *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlTableModelColumn *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlTableModelColumn, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlTableModelColumn() {
  return &QQmlTableModelColumn::staticMetaObject;
}

//  a QHash<int, QString> a ritual of QQmlTableModelColumn gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlTableModelColumn__QHash_int_QString(
    QHash<int, QString> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)
#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_table_model)
#if QT_CONFIG(qml_table_model)
#include <QtCore/qlist.h>

//  reads the data member QHash<QString, QJSValue>
//      QQmlTableModelColumn::mGetters
extern "C" Q_DECL_EXPORT
QHash<QString, QJSValue> *ritual_get_20QQmlTableModelColumn8mGetters(
    QQmlTableModelColumn *self) {
  return &self->mGetters;
}

//  writes the data member QHash<QString, QJSValue>
//      QQmlTableModelColumn::mGetters
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlTableModelColumn8mGetters(
    QQmlTableModelColumn *self,
    const QHash<QString, QJSValue> *value) {
  self->mGetters = *value;
}

//  QList<QQmlTableModelColumn *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlTableModelColumn *> *ritual_list_make_QQmlTableModelColumn_ptr() {
  return new QList<QQmlTableModelColumn *>();
}

//  void QList<QQmlTableModelColumn *>::append(const QQmlTableModelColumn *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlTableModelColumn_ptr(
    QList<QQmlTableModelColumn *> *self,
    QQmlTableModelColumn *element) {
  self->append(element);
}

//  qsizetype QList<QQmlTableModelColumn *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlTableModelColumn_ptr(
    const QList<QQmlTableModelColumn *> *self) {
  return self->size();
}

//  const QQmlTableModelColumn * &QList<QQmlTableModelColumn *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlTableModelColumn *ritual_list_at_QQmlTableModelColumn_ptr(
    const QList<QQmlTableModelColumn *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlTableModelColumn *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlTableModelColumn_ptr(
    QList<QQmlTableModelColumn *> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)
#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_table_model)
#if QT_CONFIG(qml_table_model)

//  the QMetaType of QList<QQmlTableModelColumn *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlTableModelColumn_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQmlTableModelColumn *>>());
}

//  the QMetaSequence of QList<QQmlTableModelColumn *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlTableModelColumn_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlTableModelColumn *>>());
}

#endif  // QT_CONFIG(qml_table_model)
#endif  // QT_CONFIG(qml_table_model)
