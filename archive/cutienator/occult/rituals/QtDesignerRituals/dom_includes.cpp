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

//  DomIncludes::DomIncludes()
extern "C" Q_DECL_EXPORT
DomIncludes *ritual_ZN11DomIncludesC1Ev() {
  return new DomIncludes();
}

//  DomIncludes::~DomIncludes()
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomIncludesD1Ev(DomIncludes *self) {
  delete self;
}

//  void DomIncludes::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomIncludes4readER16QXmlStreamReader(
    DomIncludes *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomIncludes::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11DomIncludes5writeER16QXmlStreamWriterRK7QString(
    const DomIncludes *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomInclude *> DomIncludes::elementInclude() const
extern "C" Q_DECL_EXPORT
QList<DomInclude *> *ritual_ZNK11DomIncludes14elementIncludeEv(
    const DomIncludes *self) {
  return new QList<DomInclude *>(self->elementInclude());
}

//  void DomIncludes::setElementInclude(const QList<DomInclude *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN11DomIncludes17setElementIncludeERK5QListIP10DomIncludeE(
    DomIncludes *self,
    const QList<DomInclude *> *a) {
  self->setElementInclude(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomIncludes::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_11DomIncludes10m_children(DomIncludes *self) {
  return self->m_children;
}

//  writes the data member uint DomIncludes::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_11DomIncludes10m_children(DomIncludes *self, uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomInclude *> DomIncludes::m_include
extern "C" Q_DECL_EXPORT
QList<DomInclude *> *ritual_get_11DomIncludes9m_include(DomIncludes *self) {
  return &self->m_include;
}

//  writes the data member QList<DomInclude *> DomIncludes::m_include
extern "C" Q_DECL_EXPORT
void ritual_set_11DomIncludes9m_include(
    DomIncludes *self,
    const QList<DomInclude *> *value) {
  self->m_include = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomIncludes, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomIncludes() {
  return new QMetaType(QMetaType::fromType<DomIncludes>());
}
