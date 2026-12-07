//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qmetatype.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, instances of templates of the class: 7. Kept as it is when the
//  generator runs again.
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <utility>

//  QtMetaTypePrivate::QPairVariantInterfaceImpl::QPairVariantInterfaceImpl()
extern "C" Q_DECL_EXPORT
QtMetaTypePrivate::QPairVariantInterfaceImpl *ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplC1Ev() {
  return new QtMetaTypePrivate::QPairVariantInterfaceImpl();
}

//  void QtMetaTypePrivate::QPairVariantInterfaceImpl::first(void *dataPtr)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QtMetaTypePrivate25QPairVariantInterfaceImpl5firstEPv(
    const QtMetaTypePrivate::QPairVariantInterfaceImpl *self,
    void *dataPtr) {
  self->first(dataPtr);
}

//  void QtMetaTypePrivate::QPairVariantInterfaceImpl::second(void *dataPtr)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK17QtMetaTypePrivate25QPairVariantInterfaceImpl6secondEPv(
    const QtMetaTypePrivate::QPairVariantInterfaceImpl *self,
    void *dataPtr) {
  self->second(dataPtr);
}

//  QtMetaTypePrivate::QPairVariantInterfaceImpl::~QPairVariantInterfaceImpl(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplD1Ev(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self) {
  delete self;
}

//  
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::QPairVariantInterfaceImpl<std::pair<int,
//      int>>(const std::pair<int, int> *p)
extern "C" Q_DECL_EXPORT
QtMetaTypePrivate::QPairVariantInterfaceImpl * ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplC2ISt4pairIiiEEEPKT_(
    const std::pair<int, int> *p) {
  return new QtMetaTypePrivate::QPairVariantInterfaceImpl(p);
}

//  
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::QPairVariantInterfaceImpl<std::pair<QString,
//      int>>(const std::pair<QString, int> *p)
extern "C" Q_DECL_EXPORT
QtMetaTypePrivate::QPairVariantInterfaceImpl * ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplC2ISt4pairI7QStringiEEEPKT_(
    const std::pair<QString, int> *p) {
  return new QtMetaTypePrivate::QPairVariantInterfaceImpl(p);
}

//  
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::QPairVariantInterfaceImpl<std::pair<QString,
//      QVariant>>(const std::pair<QString, QVariant> *p)
extern "C" Q_DECL_EXPORT
QtMetaTypePrivate::QPairVariantInterfaceImpl * ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplC2ISt4pairI7QString8QVariantEEEPKT_(
    const std::pair<QString, QVariant> *p) {
  return new QtMetaTypePrivate::QPairVariantInterfaceImpl(p);
}

//  static void
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::getFirstImpl<std::pair<int,
//      int>>(const void *const *pair, void *dataPtr)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImpl12getFirstImplISt4pairIiiEEEvPKPKvPv(
    const void *const *pair,
    void *dataPtr) {
  QtMetaTypePrivate::QPairVariantInterfaceImpl::getFirstImpl<std::pair<int, int>>(pair, dataPtr);
}

//  static void
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::getFirstImpl<std::pair<QString,
//      QVariant>>(const void *const *pair, void *dataPtr)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImpl12getFirstImplISt4pairI7QString8QVariantEEEvPKPKvPv(
    const void *const *pair,
    void *dataPtr) {
  QtMetaTypePrivate::QPairVariantInterfaceImpl::getFirstImpl<std::pair<QString, QVariant>>(pair, dataPtr);
}

//  static void
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::getSecondImpl<std::pair<int,
//      int>>(const void *const *pair, void *dataPtr)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImpl13getSecondImplISt4pairIiiEEEvPKPKvPv(
    const void *const *pair,
    void *dataPtr) {
  QtMetaTypePrivate::QPairVariantInterfaceImpl::getSecondImpl<std::pair<int, int>>(pair, dataPtr);
}

//  static void
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::getSecondImpl<std::pair<QString,
//      QVariant>>(const void *const *pair, void *dataPtr)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImpl13getSecondImplISt4pairI7QString8QVariantEEEvPKPKvPv(
    const void *const *pair,
    void *dataPtr) {
  QtMetaTypePrivate::QPairVariantInterfaceImpl::getSecondImpl<std::pair<QString, QVariant>>(pair, dataPtr);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtMetaTypePrivate::QPairVariantInterfaceImpl::QPairVariantInterfaceImpl(c
//      onst QtMetaTypePrivate::QPairVariantInterfaceImpl &other)
extern "C" Q_DECL_EXPORT
QtMetaTypePrivate::QPairVariantInterfaceImpl *ritual_ZN17QtMetaTypePrivate25QPairVariantInterfaceImplC1ERKS0_(
    const QtMetaTypePrivate::QPairVariantInterfaceImpl *other) {
  return new QtMetaTypePrivate::QPairVariantInterfaceImpl(*other);
}

//  reads the data member const void *
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_pair
extern "C" Q_DECL_EXPORT
const void *ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl5_pair(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self) {
  return self->_pair;
}

//  writes the data member const void *
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_pair
extern "C" Q_DECL_EXPORT
void ritual_set_17QtMetaTypePrivate25QPairVariantInterfaceImpl5_pair(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self,
    const void *value) {
  self->_pair = value;
}

//  reads the data member QMetaType
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl15_metaType_first(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self) {
  return &self->_metaType_first;
}

//  writes the data member QMetaType
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_first
extern "C" Q_DECL_EXPORT
void ritual_set_17QtMetaTypePrivate25QPairVariantInterfaceImpl15_metaType_first(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self,
    const QMetaType *value) {
  self->_metaType_first = *value;
}

//  reads the data member QMetaType
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl16_metaType_second(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self) {
  return &self->_metaType_second;
}

//  writes the data member QMetaType
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_metaType_second
extern "C" Q_DECL_EXPORT
void ritual_set_17QtMetaTypePrivate25QPairVariantInterfaceImpl16_metaType_second(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self,
    const QMetaType *value) {
  self->_metaType_second = *value;
}

//  reads the data member getFunc
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_getFirst
extern "C" Q_DECL_EXPORT
void *ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl9_getFirst(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self) {
  return reinterpret_cast<void *>(self->_getFirst);
}

//  writes the data member getFunc
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_getFirst
extern "C" Q_DECL_EXPORT
void ritual_set_17QtMetaTypePrivate25QPairVariantInterfaceImpl9_getFirst(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self,
    void *value) {
  self->_getFirst = reinterpret_cast<QtMetaTypePrivate::QPairVariantInterfaceImpl::getFunc>(value);
}

//  reads the data member getFunc
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_getSecond
extern "C" Q_DECL_EXPORT
void *ritual_get_17QtMetaTypePrivate25QPairVariantInterfaceImpl10_getSecond(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self) {
  return reinterpret_cast<void *>(self->_getSecond);
}

//  writes the data member getFunc
//      QtMetaTypePrivate::QPairVariantInterfaceImpl::_getSecond
extern "C" Q_DECL_EXPORT
void ritual_set_17QtMetaTypePrivate25QPairVariantInterfaceImpl10_getSecond(
    QtMetaTypePrivate::QPairVariantInterfaceImpl *self,
    void *value) {
  self->_getSecond = reinterpret_cast<QtMetaTypePrivate::QPairVariantInterfaceImpl::getFunc>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the QMetaType of QtMetaTypePrivate::QPairVariantInterfaceImpl, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtMetaTypePrivate_QPairVariantInterfaceImpl() {
  return new QMetaType(QMetaType::fromType<QtMetaTypePrivate::QPairVariantInterfaceImpl>());
}
