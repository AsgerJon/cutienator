//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomChar::DomChar()
extern "C" Q_DECL_EXPORT
DomChar *ritual_ZN7DomCharC1Ev() {
  return new DomChar();
}

//  DomChar::~DomChar()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomCharD1Ev(DomChar *self) {
  delete self;
}

//  void DomChar::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomChar4readER16QXmlStreamReader(
    DomChar *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomChar::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7DomChar5writeER16QXmlStreamWriterRK7QString(
    const DomChar *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomChar::elementUnicode() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomChar14elementUnicodeEv(const DomChar *self) {
  return self->elementUnicode();
}

//  void DomChar::setElementUnicode(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomChar17setElementUnicodeEi(DomChar *self, int a) {
  self->setElementUnicode(a);
}

//  bool DomChar::hasElementUnicode() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomChar17hasElementUnicodeEv(const DomChar *self) {
  return self->hasElementUnicode();
}

//  void DomChar::clearElementUnicode()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomChar19clearElementUnicodeEv(DomChar *self) {
  self->clearElementUnicode();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomChar::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_7DomChar10m_children(DomChar *self) {
  return self->m_children;
}

//  writes the data member uint DomChar::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_7DomChar10m_children(DomChar *self, uint value) {
  self->m_children = value;
}

//  reads the data member int DomChar::m_unicode
extern "C" Q_DECL_EXPORT
int ritual_get_7DomChar9m_unicode(DomChar *self) {
  return self->m_unicode;
}

//  writes the data member int DomChar::m_unicode
extern "C" Q_DECL_EXPORT
void ritual_set_7DomChar9m_unicode(DomChar *self, int value) {
  self->m_unicode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomChar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomChar() {
  return new QMetaType(QMetaType::fromType<DomChar>());
}
