//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qqmlxmllistmodel_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQmlXmlListModel/private/qtqmlxmllistmodelglobal_p.h>
#include <QtQmlXmlListModel/QtQmlXmlListModel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlXmlListModel/private/qqmlxmllistmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQmlXmlListModelRole that Python can take functions over in. Every QQmlXmlListModelRole
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlXmlListModelRoleCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlXmlListModelRoleCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelRoleCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelRoleCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelRoleCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelRoleCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelRoleCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlXmlListModelRole : public QQmlXmlListModelRole {
public:
  using QQmlXmlListModelRole::QQmlXmlListModelRole;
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
      CuteQQmlXmlListModelRoleCall0 call = reinterpret_cast<CuteQQmlXmlListModelRoleCall0>(taken[0]);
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
      CuteQQmlXmlListModelRoleCall1 call = reinterpret_cast<CuteQQmlXmlListModelRoleCall1>(taken[1]);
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
      CuteQQmlXmlListModelRoleCall2 call = reinterpret_cast<CuteQQmlXmlListModelRoleCall2>(taken[2]);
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
      CuteQQmlXmlListModelRoleCall3 call = reinterpret_cast<CuteQQmlXmlListModelRoleCall3>(taken[3]);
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
      CuteQQmlXmlListModelRoleCall4 call = reinterpret_cast<CuteQQmlXmlListModelRoleCall4>(taken[4]);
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
      CuteQQmlXmlListModelRoleCall5 call = reinterpret_cast<CuteQQmlXmlListModelRoleCall5>(taken[5]);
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
      CuteQQmlXmlListModelRoleCall6 call = reinterpret_cast<CuteQQmlXmlListModelRoleCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlXmlListModelRole::metaObject();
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
    return QQmlXmlListModelRole::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlXmlListModelRole::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQmlXmlListModelRole10metaObjectEv(
    const QQmlXmlListModelRole *self) {
  return self->metaObject();
}

//  void *QQmlXmlListModelRole::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQmlXmlListModelRole11qt_metacastEPKc(
    QQmlXmlListModelRole *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlXmlListModelRole::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQmlXmlListModelRole11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlXmlListModelRole *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlXmlListModelRole::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QQmlXmlListModelRole2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlXmlListModelRole::tr(s, c, n));
}

//  QQmlXmlListModelRole::QQmlXmlListModelRole()
extern "C" Q_DECL_EXPORT
QQmlXmlListModelRole *ritual_ZN20QQmlXmlListModelRoleC1Ev() {
  return new CuteQQmlXmlListModelRole();
}

//  QQmlXmlListModelRole::~QQmlXmlListModelRole()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlXmlListModelRoleD1Ev(QQmlXmlListModelRole *self) {
  delete self;
}

//  QString QQmlXmlListModelRole::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QQmlXmlListModelRole4nameEv(
    const QQmlXmlListModelRole *self) {
  return new QString(self->name());
}

//  void QQmlXmlListModelRole::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlXmlListModelRole7setNameERK7QString(
    QQmlXmlListModelRole *self,
    const QString *name) {
  self->setName(*name);
}

//  QString QQmlXmlListModelRole::elementName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QQmlXmlListModelRole11elementNameEv(
    const QQmlXmlListModelRole *self) {
  return new QString(self->elementName());
}

//  void QQmlXmlListModelRole::setElementName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlXmlListModelRole14setElementNameERK7QString(
    QQmlXmlListModelRole *self,
    const QString *name) {
  self->setElementName(*name);
}

//  QString QQmlXmlListModelRole::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QQmlXmlListModelRole13attributeNameEv(
    const QQmlXmlListModelRole *self) {
  return new QString(self->attributeName());
}

//  void QQmlXmlListModelRole::setAttributeName(const QString &attributeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlXmlListModelRole16setAttributeNameERK7QString(
    QQmlXmlListModelRole *self,
    const QString *attributeName) {
  self->setAttributeName(*attributeName);
}

//  bool QQmlXmlListModelRole::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QQmlXmlListModelRole7isValidEv(
    const QQmlXmlListModelRole *self) {
  return self->isValid();
}

//  void QQmlXmlListModelRole::nameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlXmlListModelRole11nameChangedEv(
    QQmlXmlListModelRole *self) {
  self->nameChanged();
}

//  void QQmlXmlListModelRole::elementNameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlXmlListModelRole18elementNameChangedEv(
    QQmlXmlListModelRole *self) {
  self->elementNameChanged();
}

//  void QQmlXmlListModelRole::attributeNameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQmlXmlListModelRole20attributeNameChangedEv(
    QQmlXmlListModelRole *self) {
  self->attributeNameChanged();
}

//  a Python function taken by a CuteQQmlXmlListModelRole, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlXmlListModelRole(
    QQmlXmlListModelRole *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlXmlListModelRole *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlXmlListModelRole, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlXmlListModelRole() {
  return &QQmlXmlListModelRole::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QString QQmlXmlListModelRole::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlXmlListModelRole6m_name(
    QQmlXmlListModelRole *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QQmlXmlListModelRole::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlXmlListModelRole6m_name(
    QQmlXmlListModelRole *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QString QQmlXmlListModelRole::m_elementName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlXmlListModelRole13m_elementName(
    QQmlXmlListModelRole *self) {
  return new QString(self->m_elementName);
}

//  writes the data member QString QQmlXmlListModelRole::m_elementName
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlXmlListModelRole13m_elementName(
    QQmlXmlListModelRole *self,
    const QString *value) {
  self->m_elementName = *value;
}

//  reads the data member QString QQmlXmlListModelRole::m_attributeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QQmlXmlListModelRole15m_attributeName(
    QQmlXmlListModelRole *self) {
  return new QString(self->m_attributeName);
}

//  writes the data member QString QQmlXmlListModelRole::m_attributeName
extern "C" Q_DECL_EXPORT
void ritual_set_20QQmlXmlListModelRole15m_attributeName(
    QQmlXmlListModelRole *self,
    const QString *value) {
  self->m_attributeName = *value;
}

//  QList<QQmlXmlListModelRole *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlXmlListModelRole *> *ritual_list_make_QQmlXmlListModelRole_ptr() {
  return new QList<QQmlXmlListModelRole *>();
}

//  void QList<QQmlXmlListModelRole *>::append(const QQmlXmlListModelRole *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlXmlListModelRole_ptr(
    QList<QQmlXmlListModelRole *> *self,
    QQmlXmlListModelRole *element) {
  self->append(element);
}

//  qsizetype QList<QQmlXmlListModelRole *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlXmlListModelRole_ptr(
    const QList<QQmlXmlListModelRole *> *self) {
  return self->size();
}

//  const QQmlXmlListModelRole * &QList<QQmlXmlListModelRole *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QQmlXmlListModelRole *ritual_list_at_QQmlXmlListModelRole_ptr(
    const QList<QQmlXmlListModelRole *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQmlXmlListModelRole *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlXmlListModelRole_ptr(
    QList<QQmlXmlListModelRole *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQmlXmlListModelRole *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlXmlListModelRole_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQmlXmlListModelRole *>>());
}

//  the QMetaSequence of QList<QQmlXmlListModelRole *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlXmlListModelRole_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlXmlListModelRole *>>());
}
