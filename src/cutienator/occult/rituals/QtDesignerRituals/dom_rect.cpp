//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomRect::DomRect()
extern "C" Q_DECL_EXPORT
DomRect *ritual_ZN7DomRectC1Ev() {
  return new DomRect();
}

//  DomRect::~DomRect()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRectD1Ev(DomRect *self) {
  delete self;
}

//  void DomRect::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRect4readER16QXmlStreamReader(
    DomRect *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomRect::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK7DomRect5writeER16QXmlStreamWriterRK7QString(
    const DomRect *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  int DomRect::elementX() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomRect8elementXEv(const DomRect *self) {
  return self->elementX();
}

//  void DomRect::setElementX(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRect11setElementXEi(DomRect *self, int a) {
  self->setElementX(a);
}

//  bool DomRect::hasElementX() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomRect11hasElementXEv(const DomRect *self) {
  return self->hasElementX();
}

//  void DomRect::clearElementX()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRect13clearElementXEv(DomRect *self) {
  self->clearElementX();
}

//  int DomRect::elementY() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomRect8elementYEv(const DomRect *self) {
  return self->elementY();
}

//  void DomRect::setElementY(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRect11setElementYEi(DomRect *self, int a) {
  self->setElementY(a);
}

//  bool DomRect::hasElementY() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomRect11hasElementYEv(const DomRect *self) {
  return self->hasElementY();
}

//  void DomRect::clearElementY()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRect13clearElementYEv(DomRect *self) {
  self->clearElementY();
}

//  int DomRect::elementWidth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomRect12elementWidthEv(const DomRect *self) {
  return self->elementWidth();
}

//  void DomRect::setElementWidth(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRect15setElementWidthEi(DomRect *self, int a) {
  self->setElementWidth(a);
}

//  bool DomRect::hasElementWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomRect15hasElementWidthEv(const DomRect *self) {
  return self->hasElementWidth();
}

//  void DomRect::clearElementWidth()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRect17clearElementWidthEv(DomRect *self) {
  self->clearElementWidth();
}

//  int DomRect::elementHeight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7DomRect13elementHeightEv(const DomRect *self) {
  return self->elementHeight();
}

//  void DomRect::setElementHeight(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRect16setElementHeightEi(DomRect *self, int a) {
  self->setElementHeight(a);
}

//  bool DomRect::hasElementHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7DomRect16hasElementHeightEv(const DomRect *self) {
  return self->hasElementHeight();
}

//  void DomRect::clearElementHeight()
extern "C" Q_DECL_EXPORT
void ritual_ZN7DomRect18clearElementHeightEv(DomRect *self) {
  self->clearElementHeight();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomRect::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_7DomRect10m_children(DomRect *self) {
  return self->m_children;
}

//  writes the data member uint DomRect::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_7DomRect10m_children(DomRect *self, uint value) {
  self->m_children = value;
}

//  reads the data member int DomRect::m_x
extern "C" Q_DECL_EXPORT
int ritual_get_7DomRect3m_x(DomRect *self) {
  return self->m_x;
}

//  writes the data member int DomRect::m_x
extern "C" Q_DECL_EXPORT
void ritual_set_7DomRect3m_x(DomRect *self, int value) {
  self->m_x = value;
}

//  reads the data member int DomRect::m_y
extern "C" Q_DECL_EXPORT
int ritual_get_7DomRect3m_y(DomRect *self) {
  return self->m_y;
}

//  writes the data member int DomRect::m_y
extern "C" Q_DECL_EXPORT
void ritual_set_7DomRect3m_y(DomRect *self, int value) {
  self->m_y = value;
}

//  reads the data member int DomRect::m_width
extern "C" Q_DECL_EXPORT
int ritual_get_7DomRect7m_width(DomRect *self) {
  return self->m_width;
}

//  writes the data member int DomRect::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_7DomRect7m_width(DomRect *self, int value) {
  self->m_width = value;
}

//  reads the data member int DomRect::m_height
extern "C" Q_DECL_EXPORT
int ritual_get_7DomRect8m_height(DomRect *self) {
  return self->m_height;
}

//  writes the data member int DomRect::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_7DomRect8m_height(DomRect *self, int value) {
  self->m_height = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomRect, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomRect() {
  return new QMetaType(QMetaType::fromType<DomRect>());
}
