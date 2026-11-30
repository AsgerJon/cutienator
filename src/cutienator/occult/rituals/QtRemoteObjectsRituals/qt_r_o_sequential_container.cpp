//  Written by dev_tooling.RitualGenerator from the records of QtRemoteObject
//  s/6.12.0/QtRemoteObjects/private/qremoteobjectcontainers_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-30: gives the move constructors of
//  QIterator<QMetaSequence> and QConstIterator<QMetaSequence> on Windows,
//  which Qt's library there does not export (see the block after the
//  includes). Kept as it is when the generator runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectcontainers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetasequence.h>
#include <QtCore/qbytearray.h>

#if defined(Q_OS_WIN) && defined(Q_CC_MSVC)
//  Edited by hand on 2026-11-30: the move constructors the compiler
//  writes for QIterator<QMetaSequence> and QConstIterator<QMetaSequence>.
//  Code here calls them through the import table, as for every member of
//  a class Qt's library exports (the exported QSequentialIterator and
//  QSequentialConstIterator make their bases imported), but Qt's library
//  for Windows exports the copy constructors and not these. They add
//  nothing to their base, so each moves the base QBaseIterator, whose
//  move constructor Qt exports, as the compiler's would, and the import
//  table entry the calls read is given here.
static QIterator<QMetaSequence> *cuteMoveIterator(
    QIterator<QMetaSequence> *self, QIterator<QMetaSequence> *other) {
  ::new (static_cast<void *>(self))
      QBaseIterator<QMetaSequence>(std::move(*other));
  return self;
}

static QConstIterator<QMetaSequence> *cuteMoveConstIterator(
    QConstIterator<QMetaSequence> *self,
    QConstIterator<QMetaSequence> *other) {
  ::new (static_cast<void *>(self))
      QBaseIterator<QMetaSequence>(std::move(*other));
  return self;
}

__declspec(selectany) void *cuteImportMoveIterator __asm__(
    "__imp_??0?$QIterator@VQMetaSequence@@@@QEAA@$$QEAU0@@Z") =
    reinterpret_cast<void *>(&cuteMoveIterator);
__declspec(selectany) void *cuteImportMoveConstIterator __asm__(
    "__imp_??0?$QConstIterator@VQMetaSequence@@@@QEAA@$$QEAU0@@Z") =
    reinterpret_cast<void *>(&cuteMoveConstIterator);
#endif  // defined(Q_OS_WIN) && defined(Q_CC_MSVC)

//  QtROSequentialContainer::QtROSequentialContainer()
extern "C" Q_DECL_EXPORT
QtROSequentialContainer *ritual_ZN23QtROSequentialContainerC1Ev() {
  return new QtROSequentialContainer();
}

//  QtROSequentialContainer::QtROSequentialContainer(const
//      QMetaSequence::Iterable &lst)
extern "C" Q_DECL_EXPORT
QtROSequentialContainer *ritual_ZN23QtROSequentialContainerC1ERKN22QtMetaContainerPrivate8SequenceE(
    const QtMetaContainerPrivate::Sequence *lst) {
  return new QtROSequentialContainer(*lst);
}

//  void QtROSequentialContainer::setValueType(const QByteArray
//      &valueTypeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QtROSequentialContainer12setValueTypeERK10QByteArray(
    QtROSequentialContainer *self,
    const QByteArray *valueTypeName) {
  self->setValueType(*valueTypeName);
}

//  QtROSequentialContainer::~QtROSequentialContainer()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QtROSequentialContainerD1Ev(QtROSequentialContainer *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qmetatype.h>

//  QtROSequentialContainer::QtROSequentialContainer(const
//      QtROSequentialContainer &other)
extern "C" Q_DECL_EXPORT
QtROSequentialContainer *ritual_ZN23QtROSequentialContainerC1ERKS_(
    const QtROSequentialContainer *other) {
  return new QtROSequentialContainer(*other);
}

//  reads the data member QMetaType QtROSequentialContainer::m_valueType
extern "C" Q_DECL_EXPORT
QMetaType *ritual_get_23QtROSequentialContainer11m_valueType(
    QtROSequentialContainer *self) {
  return &self->m_valueType;
}

//  writes the data member QMetaType QtROSequentialContainer::m_valueType
extern "C" Q_DECL_EXPORT
void ritual_set_23QtROSequentialContainer11m_valueType(
    QtROSequentialContainer *self,
    const QMetaType *value) {
  self->m_valueType = *value;
}

//  reads the data member QByteArray QtROSequentialContainer::m_typeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QtROSequentialContainer10m_typeName(
    QtROSequentialContainer *self) {
  return &self->m_typeName;
}

//  writes the data member QByteArray QtROSequentialContainer::m_typeName
extern "C" Q_DECL_EXPORT
void ritual_set_23QtROSequentialContainer10m_typeName(
    QtROSequentialContainer *self,
    const QByteArray *value) {
  self->m_typeName = *value;
}

//  reads the data member QByteArray QtROSequentialContainer::m_valueTypeName
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QtROSequentialContainer15m_valueTypeName(
    QtROSequentialContainer *self) {
  return &self->m_valueTypeName;
}

//  writes the data member QByteArray
//      QtROSequentialContainer::m_valueTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_23QtROSequentialContainer15m_valueTypeName(
    QtROSequentialContainer *self,
    const QByteArray *value) {
  self->m_valueTypeName = *value;
}
