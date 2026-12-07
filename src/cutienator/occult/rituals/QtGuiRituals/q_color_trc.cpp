//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcolortrc_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qcolortrc_p.h>
#include <QtGui/private/qcolortransferfunction_p.h>
#include <QtGui/private/qcolortransfertable_p.h>
#include <QtGui/private/qcolortransfergeneric_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QColorTrc::QColorTrc()
extern "C" Q_DECL_EXPORT
QColorTrc *ritual_ZN9QColorTrcC1Ev() {
  return new QColorTrc();
}

//  QColorTrc::QColorTrc(const QColorTransferFunction &fun)
extern "C" Q_DECL_EXPORT
QColorTrc *ritual_ZN9QColorTrcC1ERK22QColorTransferFunction(
    const QColorTransferFunction *fun) {
  return new QColorTrc(*fun);
}

//  QColorTrc::QColorTrc(const QColorTransferTable &table)
extern "C" Q_DECL_EXPORT
QColorTrc *ritual_ZN9QColorTrcC1ERK19QColorTransferTable(
    const QColorTransferTable *table) {
  return new QColorTrc(*table);
}

//  QColorTrc::QColorTrc(const QColorTransferGenericFunction &hdr)
extern "C" Q_DECL_EXPORT
QColorTrc *ritual_ZN9QColorTrcC1ERK29QColorTransferGenericFunction(
    const QColorTransferGenericFunction *hdr) {
  return new QColorTrc(*hdr);
}

//  QColorTrc::QColorTrc(QColorTransferFunction &&fun)
extern "C" Q_DECL_EXPORT
QColorTrc *ritual_ZN9QColorTrcC1EO22QColorTransferFunction(
    QColorTransferFunction *fun) {
  return new QColorTrc(std::move(*fun));
}

//  QColorTrc::QColorTrc(QColorTransferTable &&table)
extern "C" Q_DECL_EXPORT
QColorTrc *ritual_ZN9QColorTrcC1EO19QColorTransferTable(
    QColorTransferTable *table) {
  return new QColorTrc(std::move(*table));
}

//  QColorTrc::QColorTrc(QColorTransferGenericFunction &&hdr)
extern "C" Q_DECL_EXPORT
QColorTrc *ritual_ZN9QColorTrcC1EO29QColorTransferGenericFunction(
    QColorTransferGenericFunction *hdr) {
  return new QColorTrc(std::move(*hdr));
}

//  bool QColorTrc::isIdentity() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QColorTrc10isIdentityEv(const QColorTrc *self) {
  return self->isIdentity();
}

//  bool QColorTrc::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QColorTrc7isValidEv(const QColorTrc *self) {
  return self->isValid();
}

//  float QColorTrc::apply(float x) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9QColorTrc5applyEf(const QColorTrc *self, float x) {
  return self->apply(x);
}

//  float QColorTrc::applyExtended(float x) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9QColorTrc13applyExtendedEf(const QColorTrc *self, float x) {
  return self->applyExtended(x);
}

//  float QColorTrc::applyInverse(float x) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9QColorTrc12applyInverseEf(const QColorTrc *self, float x) {
  return self->applyInverse(x);
}

//  float QColorTrc::applyInverseExtended(float x) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK9QColorTrc20applyInverseExtendedEf(
    const QColorTrc *self,
    float x) {
  return self->applyInverseExtended(x);
}

//  const QColorTransferTable &QColorTrc::table() const
extern "C" Q_DECL_EXPORT
QColorTransferTable *ritual_ZNK9QColorTrc5tableEv(const QColorTrc *self) {
  return new QColorTransferTable(self->table());
}

//  const QColorTransferFunction &QColorTrc::fun() const
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_ZNK9QColorTrc3funEv(const QColorTrc *self) {
  return new QColorTransferFunction(self->fun());
}

//  const QColorTransferGenericFunction &QColorTrc::hdr() const
extern "C" Q_DECL_EXPORT
QColorTransferGenericFunction *ritual_ZNK9QColorTrc3hdrEv(
    const QColorTrc *self) {
  return new QColorTransferGenericFunction(self->hdr());
}

//  Type QColorTrc::type() const
extern "C" Q_DECL_EXPORT
QColorTrc::Type ritual_ZNK9QColorTrc4typeEv(const QColorTrc *self) {
  return self->type();
}

//  bool operator==(const QColorTrc &lhs, const QColorTrc &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK9QColorTrcS1_(const QColorTrc *lhs, const QColorTrc *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QColorTrc &lhs, const QColorTrc &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK9QColorTrcS1_(const QColorTrc *lhs, const QColorTrc *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QColorTrc::~QColorTrc()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QColorTrcD1Ev(QColorTrc *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QColorTrc::QColorTrc(const QColorTrc &other)
extern "C" Q_DECL_EXPORT
QColorTrc *ritual_ZN9QColorTrcC1ERKS_(const QColorTrc *other) {
  return new QColorTrc(*other);
}

//  reads the data member Type QColorTrc::m_type
extern "C" Q_DECL_EXPORT
QColorTrc::Type ritual_get_9QColorTrc6m_type(QColorTrc *self) {
  return self->m_type;
}

//  writes the data member Type QColorTrc::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_9QColorTrc6m_type(QColorTrc *self, QColorTrc::Type value) {
  self->m_type = value;
}

//  reads the data member QColorTransferFunction QColorTrc::m_fun
extern "C" Q_DECL_EXPORT
QColorTransferFunction *ritual_get_9QColorTrc5m_fun(QColorTrc *self) {
  return &self->m_fun;
}

//  writes the data member QColorTransferFunction QColorTrc::m_fun
extern "C" Q_DECL_EXPORT
void ritual_set_9QColorTrc5m_fun(
    QColorTrc *self,
    const QColorTransferFunction *value) {
  self->m_fun = *value;
}

//  reads the data member QColorTransferTable QColorTrc::m_table
extern "C" Q_DECL_EXPORT
QColorTransferTable *ritual_get_9QColorTrc7m_table(QColorTrc *self) {
  return &self->m_table;
}

//  writes the data member QColorTransferTable QColorTrc::m_table
extern "C" Q_DECL_EXPORT
void ritual_set_9QColorTrc7m_table(
    QColorTrc *self,
    const QColorTransferTable *value) {
  self->m_table = *value;
}

//  reads the data member QColorTransferGenericFunction QColorTrc::m_hdr
extern "C" Q_DECL_EXPORT
QColorTransferGenericFunction *ritual_get_9QColorTrc5m_hdr(QColorTrc *self) {
  return &self->m_hdr;
}

//  writes the data member QColorTransferGenericFunction QColorTrc::m_hdr
extern "C" Q_DECL_EXPORT
void ritual_set_9QColorTrc5m_hdr(
    QColorTrc *self,
    const QColorTransferGenericFunction *value) {
  self->m_hdr = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QColorTrc, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColorTrc() {
  return new QMetaType(QMetaType::fromType<QColorTrc>());
}
