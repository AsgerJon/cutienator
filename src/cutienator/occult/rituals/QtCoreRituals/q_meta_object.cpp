//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qobjectdefs.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_invoke_callable, for
//  QMetaObject.invokeMethodCallableHelper.
#include <QtCore/qobjectdefs.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qbytearray.h>

//  const char *QMetaObject::className() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK11QMetaObject9classNameEv(const QMetaObject *self) {
  return self->className();
}

//  const QMetaObject *QMetaObject::superClass() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QMetaObject10superClassEv(
    const QMetaObject *self) {
  return self->superClass();
}

//  bool QMetaObject::inherits(const QMetaObject *metaObject) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QMetaObject8inheritsEPKS_(
    const QMetaObject *self,
    const QMetaObject *metaObject) {
  return self->inherits(metaObject);
}

//  QObject *QMetaObject::cast(QObject *obj) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK11QMetaObject4castEP7QObject(
    const QMetaObject *self,
    QObject *obj) {
  return self->cast(obj);
}

//  const QObject *QMetaObject::cast(const QObject *obj) const
extern "C" Q_DECL_EXPORT
const QObject *ritual_ZNK11QMetaObject4castEPK7QObject(
    const QMetaObject *self,
    const QObject *obj) {
  return self->cast(obj);
}

#if !defined(QT_NO_TRANSLATION) || defined(Q_QDOC)
//  QString QMetaObject::tr(const char *s, const char *c, int n) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QMetaObject2trEPKcS1_i(
    const QMetaObject *self,
    const char *s,
    const char *c,
    int n) {
  return new QString(self->tr(s, c, n));
}
#endif  // !defined(QT_NO_TRANSLATION) || defined(Q_QDOC)

//  QMetaType QMetaObject::metaType() const
extern "C" Q_DECL_EXPORT
QMetaType *ritual_ZNK11QMetaObject8metaTypeEv(const QMetaObject *self) {
  return new QMetaType(self->metaType());
}

//  int QMetaObject::methodOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject12methodOffsetEv(const QMetaObject *self) {
  return self->methodOffset();
}

//  int QMetaObject::enumeratorOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject16enumeratorOffsetEv(const QMetaObject *self) {
  return self->enumeratorOffset();
}

//  int QMetaObject::propertyOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject14propertyOffsetEv(const QMetaObject *self) {
  return self->propertyOffset();
}

//  int QMetaObject::classInfoOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject15classInfoOffsetEv(const QMetaObject *self) {
  return self->classInfoOffset();
}

//  int QMetaObject::constructorCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject16constructorCountEv(const QMetaObject *self) {
  return self->constructorCount();
}

//  int QMetaObject::methodCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject11methodCountEv(const QMetaObject *self) {
  return self->methodCount();
}

//  int QMetaObject::enumeratorCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject15enumeratorCountEv(const QMetaObject *self) {
  return self->enumeratorCount();
}

//  int QMetaObject::propertyCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject13propertyCountEv(const QMetaObject *self) {
  return self->propertyCount();
}

//  int QMetaObject::classInfoCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject14classInfoCountEv(const QMetaObject *self) {
  return self->classInfoCount();
}

//  int QMetaObject::indexOfConstructor(const char *constructor) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject18indexOfConstructorEPKc(
    const QMetaObject *self,
    const char *constructor) {
  return self->indexOfConstructor(constructor);
}

//  int QMetaObject::indexOfMethod(const char *method) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject13indexOfMethodEPKc(
    const QMetaObject *self,
    const char *method) {
  return self->indexOfMethod(method);
}

//  int QMetaObject::indexOfSignal(const char *signal) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject13indexOfSignalEPKc(
    const QMetaObject *self,
    const char *signal) {
  return self->indexOfSignal(signal);
}

//  int QMetaObject::indexOfSlot(const char *slot) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject11indexOfSlotEPKc(
    const QMetaObject *self,
    const char *slot) {
  return self->indexOfSlot(slot);
}

//  int QMetaObject::indexOfEnumerator(const char *name) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject17indexOfEnumeratorEPKc(
    const QMetaObject *self,
    const char *name) {
  return self->indexOfEnumerator(name);
}

//  int QMetaObject::indexOfProperty(const char *name) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject15indexOfPropertyEPKc(
    const QMetaObject *self,
    const char *name) {
  return self->indexOfProperty(name);
}

//  int QMetaObject::indexOfClassInfo(const char *name) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject16indexOfClassInfoEPKc(
    const QMetaObject *self,
    const char *name) {
  return self->indexOfClassInfo(name);
}

//  QMetaMethod QMetaObject::constructor(int index) const
extern "C" Q_DECL_EXPORT
QMetaMethod *ritual_ZNK11QMetaObject11constructorEi(
    const QMetaObject *self,
    int index) {
  return new QMetaMethod(self->constructor(index));
}

//  QMetaMethod QMetaObject::method(int index) const
extern "C" Q_DECL_EXPORT
QMetaMethod *ritual_ZNK11QMetaObject6methodEi(
    const QMetaObject *self,
    int index) {
  return new QMetaMethod(self->method(index));
}

//  QMetaEnum QMetaObject::enumerator(int index) const
extern "C" Q_DECL_EXPORT
QMetaEnum *ritual_ZNK11QMetaObject10enumeratorEi(
    const QMetaObject *self,
    int index) {
  return new QMetaEnum(self->enumerator(index));
}

//  QMetaProperty QMetaObject::property(int index) const
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_ZNK11QMetaObject8propertyEi(
    const QMetaObject *self,
    int index) {
  return new QMetaProperty(self->property(index));
}

//  QMetaClassInfo QMetaObject::classInfo(int index) const
extern "C" Q_DECL_EXPORT
QMetaClassInfo *ritual_ZNK11QMetaObject9classInfoEi(
    const QMetaObject *self,
    int index) {
  return new QMetaClassInfo(self->classInfo(index));
}

//  QMetaProperty QMetaObject::userProperty() const
extern "C" Q_DECL_EXPORT
QMetaProperty *ritual_ZNK11QMetaObject12userPropertyEv(
    const QMetaObject *self) {
  return new QMetaProperty(self->userProperty());
}

//  bool QMetaObject::checkConnectArgs(const char *signal, const char
//      *method)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject16checkConnectArgsEPKcS1_(
    const char *signal,
    const char *method) {
  return QMetaObject::checkConnectArgs(signal, method);
}

//  bool QMetaObject::checkConnectArgs(const QMetaMethod &signal, const
//      QMetaMethod &method)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject16checkConnectArgsERK11QMetaMethodS2_(
    const QMetaMethod *signal,
    const QMetaMethod *method) {
  return QMetaObject::checkConnectArgs(*signal, *method);
}

//  QByteArray QMetaObject::normalizedSignature(const char *method)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN11QMetaObject19normalizedSignatureEPKc(
    const char *method) {
  return new QByteArray(QMetaObject::normalizedSignature(method));
}

//  QByteArray QMetaObject::normalizedType(const char *type)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN11QMetaObject14normalizedTypeEPKc(const char *type) {
  return new QByteArray(QMetaObject::normalizedType(type));
}

//  Connection QMetaObject::connect(const QObject *sender, int signal_index,
//      const QObject *receiver, int method_index, int type, int *types)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN11QMetaObject7connectEPK7QObjectiS2_iiPi(
    const QObject *sender,
    int signal_index,
    const QObject *receiver,
    int method_index,
    int type,
    int *types) {
  return new QMetaObject::Connection(
      QMetaObject::connect(
          sender,
          signal_index,
          receiver,
          method_index,
          type,
          types));
}

//  bool QMetaObject::disconnect(const QObject *sender, int signal_index,
//      const QObject *receiver, int method_index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject10disconnectEPK7QObjectiS2_i(
    const QObject *sender,
    int signal_index,
    const QObject *receiver,
    int method_index) {
  return QMetaObject::disconnect(
      sender,
      signal_index,
      receiver,
      method_index);
}

//  bool QMetaObject::disconnectOne(const QObject *sender, int signal_index,
//      const QObject *receiver, int method_index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject13disconnectOneEPK7QObjectiS2_i(
    const QObject *sender,
    int signal_index,
    const QObject *receiver,
    int method_index) {
  return QMetaObject::disconnectOne(
      sender,
      signal_index,
      receiver,
      method_index);
}

//  void QMetaObject::connectSlotsByName(QObject *o)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaObject18connectSlotsByNameEP7QObject(QObject *o) {
  QMetaObject::connectSlotsByName(o);
}

//  void QMetaObject::activate(QObject *sender, int signal_index, void
//      **argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaObject8activateEP7QObjectiPPv(
    QObject *sender,
    int signal_index,
    void **argv) {
  QMetaObject::activate(sender, signal_index, argv);
}

//  void QMetaObject::activate(QObject *sender, const QMetaObject *a1, int
//      local_signal_index, void **argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaObject8activateEP7QObjectPKS_iPPv(
    QObject *sender,
    const QMetaObject *a1,
    int local_signal_index,
    void **argv) {
  QMetaObject::activate(sender, a1, local_signal_index, argv);
}

//  void QMetaObject::activate(QObject *sender, int signal_offset, int
//      local_signal_index, void **argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaObject8activateEP7QObjectiiPPv(
    QObject *sender,
    int signal_offset,
    int local_signal_index,
    void **argv) {
  QMetaObject::activate(sender, signal_offset, local_signal_index, argv);
}

#if QT_VERSION <= QT_VERSION_CHECK(7, 0, 0)
//  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
//      Qt::ConnectionType a2, QGenericReturnArgument ret, QGenericArgument
//      val0, QGenericArgument val1, QGenericArgument val2, QGenericArgument
//      val3, QGenericArgument val4, QGenericArgument val5, QGenericArgument
//      val6, QGenericArgument val7, QGenericArgument val8, QGenericArgument
//      val9)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject12invokeMethodEP7QObjectPKcN2Qt14ConnectionTypeE22QGenericReturnArgument16QGenericArgumentS7_S7_S7_S7_S7_S7_S7_S7_S7_(
    QObject *obj,
    const char *member,
    Qt::ConnectionType a2,
    const QGenericReturnArgument *ret,
    const QGenericArgument *val0,
    const QGenericArgument *val1,
    const QGenericArgument *val2,
    const QGenericArgument *val3,
    const QGenericArgument *val4,
    const QGenericArgument *val5,
    const QGenericArgument *val6,
    const QGenericArgument *val7,
    const QGenericArgument *val8,
    const QGenericArgument *val9) {
  return QMetaObject::invokeMethod(
      obj,
      member,
      a2,
      *ret,
      *val0,
      *val1,
      *val2,
      *val3,
      *val4,
      *val5,
      *val6,
      *val7,
      *val8,
      *val9);
}
#endif  // QT_VERSION <= QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION <= QT_VERSION_CHECK(7, 0, 0)
//  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
//      QGenericReturnArgument ret, QGenericArgument val0, QGenericArgument
//      val1, QGenericArgument val2, QGenericArgument val3, QGenericArgument
//      val4, QGenericArgument val5, QGenericArgument val6, QGenericArgument
//      val7, QGenericArgument val8, QGenericArgument val9)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject12invokeMethodEP7QObjectPKc22QGenericReturnArgument16QGenericArgumentS5_S5_S5_S5_S5_S5_S5_S5_S5_(
    QObject *obj,
    const char *member,
    const QGenericReturnArgument *ret,
    const QGenericArgument *val0,
    const QGenericArgument *val1,
    const QGenericArgument *val2,
    const QGenericArgument *val3,
    const QGenericArgument *val4,
    const QGenericArgument *val5,
    const QGenericArgument *val6,
    const QGenericArgument *val7,
    const QGenericArgument *val8,
    const QGenericArgument *val9) {
  return QMetaObject::invokeMethod(
      obj,
      member,
      *ret,
      *val0,
      *val1,
      *val2,
      *val3,
      *val4,
      *val5,
      *val6,
      *val7,
      *val8,
      *val9);
}
#endif  // QT_VERSION <= QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION <= QT_VERSION_CHECK(7, 0, 0)
//  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
//      Qt::ConnectionType type, QGenericArgument val0, QGenericArgument
//      val1, QGenericArgument val2, QGenericArgument val3, QGenericArgument
//      val4, QGenericArgument val5, QGenericArgument val6, QGenericArgument
//      val7, QGenericArgument val8, QGenericArgument val9)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject12invokeMethodEP7QObjectPKcN2Qt14ConnectionTypeE16QGenericArgumentS6_S6_S6_S6_S6_S6_S6_S6_S6_(
    QObject *obj,
    const char *member,
    Qt::ConnectionType type,
    const QGenericArgument *val0,
    const QGenericArgument *val1,
    const QGenericArgument *val2,
    const QGenericArgument *val3,
    const QGenericArgument *val4,
    const QGenericArgument *val5,
    const QGenericArgument *val6,
    const QGenericArgument *val7,
    const QGenericArgument *val8,
    const QGenericArgument *val9) {
  return QMetaObject::invokeMethod(
      obj,
      member,
      type,
      *val0,
      *val1,
      *val2,
      *val3,
      *val4,
      *val5,
      *val6,
      *val7,
      *val8,
      *val9);
}
#endif  // QT_VERSION <= QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION <= QT_VERSION_CHECK(7, 0, 0)
//  bool QMetaObject::invokeMethod(QObject *obj, const char *member,
//      QGenericArgument val0, QGenericArgument val1, QGenericArgument val2,
//      QGenericArgument val3, QGenericArgument val4, QGenericArgument val5,
//      QGenericArgument val6, QGenericArgument val7, QGenericArgument val8,
//      QGenericArgument val9)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject12invokeMethodEP7QObjectPKc16QGenericArgumentS4_S4_S4_S4_S4_S4_S4_S4_S4_(
    QObject *obj,
    const char *member,
    const QGenericArgument *val0,
    const QGenericArgument *val1,
    const QGenericArgument *val2,
    const QGenericArgument *val3,
    const QGenericArgument *val4,
    const QGenericArgument *val5,
    const QGenericArgument *val6,
    const QGenericArgument *val7,
    const QGenericArgument *val8,
    const QGenericArgument *val9) {
  return QMetaObject::invokeMethod(
      obj,
      member,
      *val0,
      *val1,
      *val2,
      *val3,
      *val4,
      *val5,
      *val6,
      *val7,
      *val8,
      *val9);
}
#endif  // QT_VERSION <= QT_VERSION_CHECK(7, 0, 0)

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  QObject *QMetaObject::newInstance(QGenericArgument val0, QGenericArgument
//      val1, QGenericArgument val2, QGenericArgument val3, QGenericArgument
//      val4, QGenericArgument val5, QGenericArgument val6, QGenericArgument
//      val7, QGenericArgument val8, QGenericArgument val9) const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK11QMetaObject11newInstanceE16QGenericArgumentS0_S0_S0_S0_S0_S0_S0_S0_S0_(
    const QMetaObject *self,
    const QGenericArgument *val0,
    const QGenericArgument *val1,
    const QGenericArgument *val2,
    const QGenericArgument *val3,
    const QGenericArgument *val4,
    const QGenericArgument *val5,
    const QGenericArgument *val6,
    const QGenericArgument *val7,
    const QGenericArgument *val8,
    const QGenericArgument *val9) {
  return self->newInstance(
      *val0,
      *val1,
      *val2,
      *val3,
      *val4,
      *val5,
      *val6,
      *val7,
      *val8,
      *val9);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  int QMetaObject::static_metacall(Call a0, int a1, void **a2) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QMetaObject15static_metacallENS_4CallEiPPv(
    const QMetaObject *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->static_metacall(a0, a1, a2);
}

//  int QMetaObject::metacall(QObject *a0, Call a1, int a2, void **a3)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QMetaObject8metacallEP7QObjectNS_4CallEiPPv(
    QObject *a0,
    QMetaObject::Call a1,
    int a2,
    void **a3) {
  return QMetaObject::metacall(a0, a1, a2, a3);
}

//  bool QMetaObject::invokeMethodImpl(QObject *object, const char *member,
//      Qt::ConnectionType type, qsizetype parameterCount, const void *const
//      *parameters, const char *const *names, const
//      QtPrivate::QMetaTypeInterface *const *metaTypes)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject16invokeMethodImplEP7QObjectPKcN2Qt14ConnectionTypeExPKPKvPKS3_PKPKN9QtPrivate18QMetaTypeInterfaceE(
    QObject *object,
    const char *member,
    Qt::ConnectionType type,
    qsizetype parameterCount,
    const void *const *parameters,
    const char *const *names,
    const QtPrivate::QMetaTypeInterface *const *metaTypes) {
  return QMetaObject::invokeMethodImpl(
      object,
      member,
      type,
      parameterCount,
      parameters,
      names,
      metaTypes);
}

//  bool QMetaObject::invokeMethodImpl(QObject *object,
//      QtPrivate::QSlotObjectBase *slotObj, Qt::ConnectionType type,
//      qsizetype parameterCount, const void *const *params, const char
//      *const *names, const QtPrivate::QMetaTypeInterface *const *metaTypes)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QMetaObject16invokeMethodImplEP7QObjectPN9QtPrivate15QSlotObjectBaseEN2Qt14ConnectionTypeExPKPKvPKPKcPKPKNS2_18QMetaTypeInterfaceE(
    QObject *object,
    QtPrivate::QSlotObjectBase *slotObj,
    Qt::ConnectionType type,
    qsizetype parameterCount,
    const void *const *params,
    const char *const *names,
    const QtPrivate::QMetaTypeInterface *const *metaTypes) {
  return QMetaObject::invokeMethodImpl(
      object,
      slotObj,
      type,
      parameterCount,
      params,
      names,
      metaTypes);
}

//  QObject *QMetaObject::newInstanceImpl(const QMetaObject *mobj, qsizetype
//      parameterCount, const void **parameters, const char **typeNames,
//      const QtPrivate::QMetaTypeInterface **metaTypes)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN11QMetaObject15newInstanceImplEPKS_xPPKvPPKcPPKN9QtPrivate18QMetaTypeInterfaceE(
    const QMetaObject *mobj,
    qsizetype parameterCount,
    const void **parameters,
    const char **typeNames,
    const QtPrivate::QMetaTypeInterface **metaTypes) {
  return QMetaObject::newInstanceImpl(
      mobj,
      parameterCount,
      parameters,
      typeNames,
      metaTypes);
}

//  QMetaObject::Connection QMetaObject::connectImpl(const QObject *sender,
//      const QMetaMethod &signal, const QObject *receiver, void **slotPtr,
//      QtPrivate::QSlotObjectBase *slot, Qt::ConnectionType type)
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_ZN11QMetaObject11connectImplEPK7QObjectRK11QMetaMethodS2_PPvPN9QtPrivate15QSlotObjectBaseEN2Qt14ConnectionTypeE(
    const QObject *sender,
    const QMetaMethod *signal,
    const QObject *receiver,
    void **slotPtr,
    QtPrivate::QSlotObjectBase *slot,
    Qt::ConnectionType type) {
  return new QMetaObject::Connection(
      QMetaObject::connectImpl(
          sender,
          *signal,
          receiver,
          slotPtr,
          slot,
          type));
}

//  QMetaObject::~QMetaObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QMetaObjectD1Ev(QMetaObject *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QObject *QMetaObject::newInstanceImpl(const QList<QMetaObject> &mobj,
//      const void **parameters, const char **typeNames, const
//      QtPrivate::QMetaTypeInterface **metaTypes)
extern "C" Q_DECL_EXPORT
QObject *ritual_listed_ZN11QMetaObject15newInstanceImplEPKS_xPPKvPPKcPPKN9QtPrivate18QMetaTypeInterfaceE(
    const QList<QMetaObject> *mobj,
    const void **parameters,
    const char **typeNames,
    const QtPrivate::QMetaTypeInterface **metaTypes) {
  return QMetaObject::newInstanceImpl(
      mobj->constData(), qsizetype(mobj->size()),
      parameters,
      typeNames,
      metaTypes);
}

//  QMetaObject::QMetaObject()
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_ZN11QMetaObjectC1Ev() {
  return new QMetaObject();
}

//  QMetaObject::QMetaObject(const QMetaObject &other)
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_ZN11QMetaObjectC1ERKS_(const QMetaObject *other) {
  return new QMetaObject(*other);
}

//  QList<QMetaObject>::QList()
extern "C" Q_DECL_EXPORT
QList<QMetaObject> *ritual_list_make_QMetaObject() {
  return new QList<QMetaObject>();
}

//  void QList<QMetaObject>::append(const QMetaObject &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMetaObject(
    QList<QMetaObject> *self,
    const QMetaObject *element) {
  self->append(*element);
}

//  qsizetype QList<QMetaObject>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMetaObject(const QList<QMetaObject> *self) {
  return self->size();
}

//  const QMetaObject &QList<QMetaObject>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QMetaObject *ritual_list_at_QMetaObject(
    const QList<QMetaObject> *self,
    long long index) {
  return new QMetaObject(self->at(index));
}

//  QList<QMetaObject>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMetaObject(QList<QMetaObject> *self) {
  delete self;
}

//  Added by hand on 2026-11-30: the rituals of QHash<QString,
//  QMetaObject::Connection *>, which the cute class calls; written as the
//  generator writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QString, QMetaObject::Connection *>: QHash<QString, QMetaObject::Connection *>()
extern "C" Q_DECL_EXPORT
QHash<QString, QMetaObject::Connection *> *ritual_map_make_QHash_QString_QMetaObject_ptr() {
  return new QHash<QString, QMetaObject::Connection *>();
}

//  QHash<QString, QMetaObject::Connection *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QMetaObject_ptr(
    QHash<QString, QMetaObject::Connection *> *self,
    const QString *key,
    QMetaObject::Connection *value) {
  self->insert(*key, value);
}

//  QHash<QString, QMetaObject::Connection *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QMetaObject_ptr(
    const QHash<QString, QMetaObject::Connection *> *self) {
  return self->size();
}

//  QHash<QString, QMetaObject::Connection *>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QHash_QString_QMetaObject_ptr(
    const QHash<QString, QMetaObject::Connection *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QMetaObject::Connection *>: the value at a place
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_map_value_QHash_QString_QMetaObject_ptr(
    const QHash<QString, QMetaObject::Connection *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QString, QMetaObject::Connection *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QMetaObject_ptr(
    const QHash<QString, QMetaObject::Connection *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QMetaObject::Connection *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_map_get_QHash_QString_QMetaObject_ptr(
    const QHash<QString, QMetaObject::Connection *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QHash<QString, QMetaObject::Connection *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QMetaObject_ptr(QHash<QString, QMetaObject::Connection *> *self) {
  delete self;
}

//  Added by hand on 2026-12-06, for
//  QMetaObject.invokeMethodCallableHelper: Qt's template
//  'QMetaObject::invokeMethodCallableHelper<Func, Args...>(object,
//  function, type, ret, args...)' with a function of Python as 'Func'.
//
//  'CuteCallableObject' is the slot object the template makes of the
//  function, as Qt's 'QCallableObject' is of a functor of C++: Qt holds
//  it until the call is made, or never will be, and then destroys it.
//  Calling it calls 'cuteCall', a function of C that Python made, with the
//  key telling Python which function it is and the arguments as Qt hands
//  them: 'args[0]' the place of a return value, 'args[i]' the address of
//  argument i. Destroying it calls 'cuteDrop' with the key, so Python lets
//  go of the function exactly when Qt does. It is the 'CuteSlotObject' of
//  cute_slot_object.cpp over again, which that file keeps to itself; the
//  nameless namespace keeps this one to this file.
#include <QtCore/qobject.h>
#include <QtCore/qvariant.h>
#include <QtCore/qvarlengtharray.h>

namespace {

typedef void (*CuteCallableCall)(void *key, void **args);
typedef void (*CuteCallableDrop)(void *key);

class CuteCallableObject : public QtPrivate::QSlotObjectBase {
public:
  CuteCallableObject(CuteCallableCall call, CuteCallableDrop drop, void *key)
      : QtPrivate::QSlotObjectBase(&CuteCallableObject::impl),
        cuteCall(call), cuteDrop(drop), cuteKey(key) {}

  CuteCallableCall cuteCall;
  CuteCallableDrop cuteDrop;
  void *cuteKey;

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  static void impl(int which, QtPrivate::QSlotObjectBase *base,
                   QObject *receiver, void **args, bool *ret) {
#else
  static void impl(QtPrivate::QSlotObjectBase *base, QObject *receiver,
                   void **args, int which, bool *ret) {
#endif
    Q_UNUSED(receiver);
    CuteCallableObject *self = static_cast<CuteCallableObject *>(base);
    switch (which) {
    case Destroy:
      self->cuteDrop(self->cuteKey);
      delete self;
      break;
    case Call:
      self->cuteCall(self->cuteKey, args);
      break;
    case Compare:
      //  Qt compares slot objects only to end a connection, and this one
      //  is in none.
      if (ret)
        *ret = false;
      break;
    default:
      break;
    }
  }
};

}  // namespace

//  Python hands the arguments over as the values QVariants hold,
//  'values[i]' the address of one: of each, its type, the name of its
//  type and the address of its value are what Qt's
//  'QtPrivate::invokeMethodHelper' takes of an argument of C++, and 'ret'
//  gives the same three of the return value. Then, as the template does,
//  the slot object is made and handed to Qt's 'invokeMethodImpl', which
//  owns it from there: it calls it now, or copies the arguments by their
//  types and has it called later in the thread of 'object', and gives
//  false where it will not be called.
extern "C" Q_DECL_EXPORT
bool ritual_cute_invoke_callable(
    QObject *object,
    void *call,
    void *drop,
    void *key,
    int type,
    const QMetaMethodReturnArgument *ret,
    const QVariant *const *values,
    qsizetype count) {
  typedef const QtPrivate::QMetaTypeInterface *Interface;
  QVarLengthArray<const void *, 11> parameters(count + 1);
  QVarLengthArray<const char *, 11> typeNames(count + 1);
  QVarLengthArray<Interface, 11> metaTypes(count + 1);
  parameters[0] = ret->data;
  typeNames[0] = ret->name;
  metaTypes[0] = ret->metaType;
  for (qsizetype i = 0; i < count; ++i) {
    parameters[i + 1] = values[i]->constData();
    typeNames[i + 1] = values[i]->typeName();
    metaTypes[i + 1] = values[i]->metaType().iface();
  }
  return QMetaObject::invokeMethodImpl(
      object,
      new CuteCallableObject(
          reinterpret_cast<CuteCallableCall>(call),
          reinterpret_cast<CuteCallableDrop>(drop), key),
      static_cast<Qt::ConnectionType>(type),
      count + 1,
      parameters.constData(),
      typeNames.constData(),
      metaTypes.constData());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QMetaObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetaObject() {
  return new QMetaType(QMetaType::fromType<QMetaObject>());
}

//  the QMetaType of QList<QMetaObject>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMetaObject() {
  return new QMetaType(QMetaType::fromType<QList<QMetaObject>>());
}

//  the QMetaSequence of QList<QMetaObject>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMetaObject() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMetaObject>>());
}

//  the QMetaType of QHash<QString, QMetaObject *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QMetaObject_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QMetaObject *>>());
}

//  the QMetaAssociation of QHash<QString, QMetaObject *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QMetaObject_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QMetaObject *>>());
}
