//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomSize::DomSize()
extern "C" Q_DECL_EXPORT
DomSize *ritual_ZN7DomSizeC1Ev() {
  return new DomSize();
}

//  DomSize::~DomSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomSizeD1Ev(DomSize *self) {
  delete self;
}

//  void DomSize::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomSize4readER16QXmlStreamReader(
    DomSize *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomSize::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7DomSize5writeER16QXmlStreamWriterRK7QString(
    const DomSize *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomSize::elementWidth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomSize12elementWidthEv(const DomSize *self) {
  return self->elementWidth();
}

//  void DomSize::setElementWidth(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomSize15setElementWidthEi(DomSize *self, int a) {
  self->setElementWidth(a);
}

//  bool DomSize::hasElementWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomSize15hasElementWidthEv(const DomSize *self) {
  return self->hasElementWidth();
}

//  void DomSize::clearElementWidth()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomSize17clearElementWidthEv(DomSize *self) {
  self->clearElementWidth();
}

//  int DomSize::elementHeight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomSize13elementHeightEv(const DomSize *self) {
  return self->elementHeight();
}

//  void DomSize::setElementHeight(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomSize16setElementHeightEi(DomSize *self, int a) {
  self->setElementHeight(a);
}

//  bool DomSize::hasElementHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomSize16hasElementHeightEv(const DomSize *self) {
  return self->hasElementHeight();
}

//  void DomSize::clearElementHeight()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomSize18clearElementHeightEv(DomSize *self) {
  self->clearElementHeight();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomSize::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_7DomSize10m_children(DomSize *self) {
  return self->m_children;
}

//  writes the data member uint DomSize::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_7DomSize10m_children(DomSize *self, uint value) {
  self->m_children = value;
}

//  reads the data member int DomSize::m_width
extern "C" Q_DECL_EXPORT
int ritual_get_7DomSize7m_width(DomSize *self) {
  return self->m_width;
}

//  writes the data member int DomSize::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_7DomSize7m_width(DomSize *self, int value) {
  self->m_width = value;
}

//  reads the data member int DomSize::m_height
extern "C" Q_DECL_EXPORT
int ritual_get_7DomSize8m_height(DomSize *self) {
  return self->m_height;
}

//  writes the data member int DomSize::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_7DomSize8m_height(DomSize *self, int value) {
  self->m_height = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomSize, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomSize() {
  return new QMetaType(QMetaType::fromType<DomSize>());
}
