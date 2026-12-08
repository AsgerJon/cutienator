//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/connectionedit_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::CETypes::EndPoint::EndPoint(Connection *_con, Type
//      _type)
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes::EndPoint *ritual_ZN18qdesigner_internal7CETypes8EndPointC1EPNS_10ConnectionENS1_4TypeE(
    qdesigner_internal::Connection *_con,
    qdesigner_internal::CETypes::EndPoint::Type _type) {
  return new qdesigner_internal::CETypes::EndPoint(_con, _type);
}

//  bool qdesigner_internal::CETypes::EndPoint::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal7CETypes8EndPoint6isNullEv(
    const qdesigner_internal::CETypes::EndPoint *self) {
  return self->isNull();
}

//  bool qdesigner_internal::CETypes::EndPoint::operator==(const EndPoint
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal7CETypes8EndPointeqERKS1_(
    const qdesigner_internal::CETypes::EndPoint *self,
    const qdesigner_internal::CETypes::EndPoint *other) {
  return self->operator==(*other);
}

//  bool qdesigner_internal::CETypes::EndPoint::operator!=(const EndPoint
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal7CETypes8EndPointneERKS1_(
    const qdesigner_internal::CETypes::EndPoint *self,
    const qdesigner_internal::CETypes::EndPoint *other) {
  return self->operator!=(*other);
}

//  qdesigner_internal::CETypes::EndPoint::~EndPoint()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal7CETypes8EndPointD1Ev(
    qdesigner_internal::CETypes::EndPoint *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::CETypes::EndPoint::EndPoint(const
//      qdesigner_internal::CETypes::EndPoint &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes::EndPoint *ritual_ZN18qdesigner_internal7CETypes8EndPointC1ERKS1_(
    const qdesigner_internal::CETypes::EndPoint *other) {
  return new qdesigner_internal::CETypes::EndPoint(*other);
}

//  reads the data member Connection *
//      qdesigner_internal::CETypes::EndPoint::con
extern "C" Q_DECL_EXPORT
qdesigner_internal::Connection *ritual_get_18qdesigner_internal7CETypes8EndPoint3con(
    qdesigner_internal::CETypes::EndPoint *self) {
  return self->con;
}

//  writes the data member Connection *
//      qdesigner_internal::CETypes::EndPoint::con
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal7CETypes8EndPoint3con(
    qdesigner_internal::CETypes::EndPoint *self,
    qdesigner_internal::Connection *value) {
  self->con = value;
}

//  reads the data member Type qdesigner_internal::CETypes::EndPoint::type
extern "C" Q_DECL_EXPORT
qdesigner_internal::CETypes::EndPoint::Type ritual_get_18qdesigner_internal7CETypes8EndPoint4type(
    qdesigner_internal::CETypes::EndPoint *self) {
  return self->type;
}

//  writes the data member Type qdesigner_internal::CETypes::EndPoint::type
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal7CETypes8EndPoint4type(
    qdesigner_internal::CETypes::EndPoint *self,
    qdesigner_internal::CETypes::EndPoint::Type value) {
  self->type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::CETypes::EndPoint, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_CETypes_EndPoint() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::CETypes::EndPoint>());
}
