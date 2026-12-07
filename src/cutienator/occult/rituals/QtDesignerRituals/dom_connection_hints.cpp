//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  DomConnectionHints::DomConnectionHints()
extern "C" Q_DECL_EXPORT
DomConnectionHints *ritual_ZN18DomConnectionHintsC1Ev() {
  return new DomConnectionHints();
}

//  DomConnectionHints::~DomConnectionHints()
extern "C" Q_DECL_EXPORT
void ritual_ZN18DomConnectionHintsD1Ev(DomConnectionHints *self) {
  delete self;
}

//  void DomConnectionHints::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18DomConnectionHints4readER16QXmlStreamReader(
    DomConnectionHints *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomConnectionHints::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18DomConnectionHints5writeER16QXmlStreamWriterRK7QString(
    const DomConnectionHints *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomConnectionHint *> DomConnectionHints::elementHint() const
extern "C" Q_DECL_EXPORT
QList<DomConnectionHint *> *ritual_ZNK18DomConnectionHints11elementHintEv(
    const DomConnectionHints *self) {
  return new QList<DomConnectionHint *>(self->elementHint());
}

//  void DomConnectionHints::setElementHint(const QList<DomConnectionHint *>
//      &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN18DomConnectionHints14setElementHintERK5QListIP17DomConnectionHintE(
    DomConnectionHints *self,
    const QList<DomConnectionHint *> *a) {
  self->setElementHint(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomConnectionHints::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_18DomConnectionHints10m_children(DomConnectionHints *self) {
  return self->m_children;
}

//  writes the data member uint DomConnectionHints::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_18DomConnectionHints10m_children(
    DomConnectionHints *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomConnectionHint *>
//      DomConnectionHints::m_hint
extern "C" Q_DECL_EXPORT
QList<DomConnectionHint *> *ritual_get_18DomConnectionHints6m_hint(
    DomConnectionHints *self) {
  return &self->m_hint;
}

//  writes the data member QList<DomConnectionHint *>
//      DomConnectionHints::m_hint
extern "C" Q_DECL_EXPORT
void ritual_set_18DomConnectionHints6m_hint(
    DomConnectionHints *self,
    const QList<DomConnectionHint *> *value) {
  self->m_hint = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomConnectionHints, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomConnectionHints() {
  return new QMetaType(QMetaType::fromType<DomConnectionHints>());
}
