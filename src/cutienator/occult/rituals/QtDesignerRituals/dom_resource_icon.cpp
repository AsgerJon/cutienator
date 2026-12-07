//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomResourceIcon::DomResourceIcon()
extern "C" Q_DECL_EXPORT
DomResourceIcon *ritual_ZN15DomResourceIconC1Ev() {
  return new DomResourceIcon();
}

//  DomResourceIcon::~DomResourceIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIconD1Ev(DomResourceIcon *self) {
  delete self;
}

//  void DomResourceIcon::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon4readER16QXmlStreamReader(
    DomResourceIcon *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomResourceIcon::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15DomResourceIcon5writeER16QXmlStreamWriterRK7QString(
    const DomResourceIcon *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomResourceIcon::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15DomResourceIcon4textEv(const DomResourceIcon *self) {
  return new QString(self->text());
}

//  void DomResourceIcon::setText(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon7setTextERK7QString(
    DomResourceIcon *self,
    const QString *s) {
  self->setText(*s);
}

//  bool DomResourceIcon::hasAttributeTheme() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon17hasAttributeThemeEv(
    const DomResourceIcon *self) {
  return self->hasAttributeTheme();
}

//  QString DomResourceIcon::attributeTheme() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15DomResourceIcon14attributeThemeEv(
    const DomResourceIcon *self) {
  return new QString(self->attributeTheme());
}

//  void DomResourceIcon::setAttributeTheme(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon17setAttributeThemeERK7QString(
    DomResourceIcon *self,
    const QString *a) {
  self->setAttributeTheme(*a);
}

//  void DomResourceIcon::clearAttributeTheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon19clearAttributeThemeEv(
    DomResourceIcon *self) {
  self->clearAttributeTheme();
}

//  bool DomResourceIcon::hasAttributeResource() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon20hasAttributeResourceEv(
    const DomResourceIcon *self) {
  return self->hasAttributeResource();
}

//  QString DomResourceIcon::attributeResource() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15DomResourceIcon17attributeResourceEv(
    const DomResourceIcon *self) {
  return new QString(self->attributeResource());
}

//  void DomResourceIcon::setAttributeResource(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon20setAttributeResourceERK7QString(
    DomResourceIcon *self,
    const QString *a) {
  self->setAttributeResource(*a);
}

//  void DomResourceIcon::clearAttributeResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon22clearAttributeResourceEv(
    DomResourceIcon *self) {
  self->clearAttributeResource();
}

//  DomResourcePixmap *DomResourceIcon::elementNormalOff() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZNK15DomResourceIcon16elementNormalOffEv(
    const DomResourceIcon *self) {
  return self->elementNormalOff();
}

//  DomResourcePixmap *DomResourceIcon::takeElementNormalOff()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZN15DomResourceIcon20takeElementNormalOffEv(
    DomResourceIcon *self) {
  return self->takeElementNormalOff();
}

//  void DomResourceIcon::setElementNormalOff(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon19setElementNormalOffEP17DomResourcePixmap(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementNormalOff(a);
}

//  bool DomResourceIcon::hasElementNormalOff() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon19hasElementNormalOffEv(
    const DomResourceIcon *self) {
  return self->hasElementNormalOff();
}

//  void DomResourceIcon::clearElementNormalOff()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon21clearElementNormalOffEv(
    DomResourceIcon *self) {
  self->clearElementNormalOff();
}

//  DomResourcePixmap *DomResourceIcon::elementNormalOn() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZNK15DomResourceIcon15elementNormalOnEv(
    const DomResourceIcon *self) {
  return self->elementNormalOn();
}

//  DomResourcePixmap *DomResourceIcon::takeElementNormalOn()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZN15DomResourceIcon19takeElementNormalOnEv(
    DomResourceIcon *self) {
  return self->takeElementNormalOn();
}

//  void DomResourceIcon::setElementNormalOn(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon18setElementNormalOnEP17DomResourcePixmap(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementNormalOn(a);
}

//  bool DomResourceIcon::hasElementNormalOn() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon18hasElementNormalOnEv(
    const DomResourceIcon *self) {
  return self->hasElementNormalOn();
}

//  void DomResourceIcon::clearElementNormalOn()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon20clearElementNormalOnEv(
    DomResourceIcon *self) {
  self->clearElementNormalOn();
}

//  DomResourcePixmap *DomResourceIcon::elementDisabledOff() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZNK15DomResourceIcon18elementDisabledOffEv(
    const DomResourceIcon *self) {
  return self->elementDisabledOff();
}

//  DomResourcePixmap *DomResourceIcon::takeElementDisabledOff()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZN15DomResourceIcon22takeElementDisabledOffEv(
    DomResourceIcon *self) {
  return self->takeElementDisabledOff();
}

//  void DomResourceIcon::setElementDisabledOff(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon21setElementDisabledOffEP17DomResourcePixmap(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementDisabledOff(a);
}

//  bool DomResourceIcon::hasElementDisabledOff() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon21hasElementDisabledOffEv(
    const DomResourceIcon *self) {
  return self->hasElementDisabledOff();
}

//  void DomResourceIcon::clearElementDisabledOff()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon23clearElementDisabledOffEv(
    DomResourceIcon *self) {
  self->clearElementDisabledOff();
}

//  DomResourcePixmap *DomResourceIcon::elementDisabledOn() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZNK15DomResourceIcon17elementDisabledOnEv(
    const DomResourceIcon *self) {
  return self->elementDisabledOn();
}

//  DomResourcePixmap *DomResourceIcon::takeElementDisabledOn()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZN15DomResourceIcon21takeElementDisabledOnEv(
    DomResourceIcon *self) {
  return self->takeElementDisabledOn();
}

//  void DomResourceIcon::setElementDisabledOn(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon20setElementDisabledOnEP17DomResourcePixmap(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementDisabledOn(a);
}

//  bool DomResourceIcon::hasElementDisabledOn() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon20hasElementDisabledOnEv(
    const DomResourceIcon *self) {
  return self->hasElementDisabledOn();
}

//  void DomResourceIcon::clearElementDisabledOn()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon22clearElementDisabledOnEv(
    DomResourceIcon *self) {
  self->clearElementDisabledOn();
}

//  DomResourcePixmap *DomResourceIcon::elementActiveOff() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZNK15DomResourceIcon16elementActiveOffEv(
    const DomResourceIcon *self) {
  return self->elementActiveOff();
}

//  DomResourcePixmap *DomResourceIcon::takeElementActiveOff()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZN15DomResourceIcon20takeElementActiveOffEv(
    DomResourceIcon *self) {
  return self->takeElementActiveOff();
}

//  void DomResourceIcon::setElementActiveOff(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon19setElementActiveOffEP17DomResourcePixmap(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementActiveOff(a);
}

//  bool DomResourceIcon::hasElementActiveOff() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon19hasElementActiveOffEv(
    const DomResourceIcon *self) {
  return self->hasElementActiveOff();
}

//  void DomResourceIcon::clearElementActiveOff()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon21clearElementActiveOffEv(
    DomResourceIcon *self) {
  self->clearElementActiveOff();
}

//  DomResourcePixmap *DomResourceIcon::elementActiveOn() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZNK15DomResourceIcon15elementActiveOnEv(
    const DomResourceIcon *self) {
  return self->elementActiveOn();
}

//  DomResourcePixmap *DomResourceIcon::takeElementActiveOn()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZN15DomResourceIcon19takeElementActiveOnEv(
    DomResourceIcon *self) {
  return self->takeElementActiveOn();
}

//  void DomResourceIcon::setElementActiveOn(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon18setElementActiveOnEP17DomResourcePixmap(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementActiveOn(a);
}

//  bool DomResourceIcon::hasElementActiveOn() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon18hasElementActiveOnEv(
    const DomResourceIcon *self) {
  return self->hasElementActiveOn();
}

//  void DomResourceIcon::clearElementActiveOn()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon20clearElementActiveOnEv(
    DomResourceIcon *self) {
  self->clearElementActiveOn();
}

//  DomResourcePixmap *DomResourceIcon::elementSelectedOff() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZNK15DomResourceIcon18elementSelectedOffEv(
    const DomResourceIcon *self) {
  return self->elementSelectedOff();
}

//  DomResourcePixmap *DomResourceIcon::takeElementSelectedOff()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZN15DomResourceIcon22takeElementSelectedOffEv(
    DomResourceIcon *self) {
  return self->takeElementSelectedOff();
}

//  void DomResourceIcon::setElementSelectedOff(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon21setElementSelectedOffEP17DomResourcePixmap(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementSelectedOff(a);
}

//  bool DomResourceIcon::hasElementSelectedOff() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon21hasElementSelectedOffEv(
    const DomResourceIcon *self) {
  return self->hasElementSelectedOff();
}

//  void DomResourceIcon::clearElementSelectedOff()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon23clearElementSelectedOffEv(
    DomResourceIcon *self) {
  self->clearElementSelectedOff();
}

//  DomResourcePixmap *DomResourceIcon::elementSelectedOn() const
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZNK15DomResourceIcon17elementSelectedOnEv(
    const DomResourceIcon *self) {
  return self->elementSelectedOn();
}

//  DomResourcePixmap *DomResourceIcon::takeElementSelectedOn()
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_ZN15DomResourceIcon21takeElementSelectedOnEv(
    DomResourceIcon *self) {
  return self->takeElementSelectedOn();
}

//  void DomResourceIcon::setElementSelectedOn(DomResourcePixmap *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon20setElementSelectedOnEP17DomResourcePixmap(
    DomResourceIcon *self,
    DomResourcePixmap *a) {
  self->setElementSelectedOn(a);
}

//  bool DomResourceIcon::hasElementSelectedOn() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomResourceIcon20hasElementSelectedOnEv(
    const DomResourceIcon *self) {
  return self->hasElementSelectedOn();
}

//  void DomResourceIcon::clearElementSelectedOn()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomResourceIcon22clearElementSelectedOnEv(
    DomResourceIcon *self) {
  self->clearElementSelectedOn();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomResourceIcon::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_15DomResourceIcon6m_text(DomResourceIcon *self) {
  return new QString(self->m_text);
}

//  writes the data member QString DomResourceIcon::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon6m_text(
    DomResourceIcon *self,
    const QString *value) {
  self->m_text = *value;
}

//  reads the data member QString DomResourceIcon::m_attr_theme
extern "C" Q_DECL_EXPORT
QString *ritual_get_15DomResourceIcon12m_attr_theme(DomResourceIcon *self) {
  return new QString(self->m_attr_theme);
}

//  writes the data member QString DomResourceIcon::m_attr_theme
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon12m_attr_theme(
    DomResourceIcon *self,
    const QString *value) {
  self->m_attr_theme = *value;
}

//  reads the data member bool DomResourceIcon::m_has_attr_theme
extern "C" Q_DECL_EXPORT
bool ritual_get_15DomResourceIcon16m_has_attr_theme(DomResourceIcon *self) {
  return self->m_has_attr_theme;
}

//  writes the data member bool DomResourceIcon::m_has_attr_theme
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon16m_has_attr_theme(
    DomResourceIcon *self,
    bool value) {
  self->m_has_attr_theme = value;
}

//  reads the data member QString DomResourceIcon::m_attr_resource
extern "C" Q_DECL_EXPORT
QString *ritual_get_15DomResourceIcon15m_attr_resource(
    DomResourceIcon *self) {
  return new QString(self->m_attr_resource);
}

//  writes the data member QString DomResourceIcon::m_attr_resource
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon15m_attr_resource(
    DomResourceIcon *self,
    const QString *value) {
  self->m_attr_resource = *value;
}

//  reads the data member bool DomResourceIcon::m_has_attr_resource
extern "C" Q_DECL_EXPORT
bool ritual_get_15DomResourceIcon19m_has_attr_resource(
    DomResourceIcon *self) {
  return self->m_has_attr_resource;
}

//  writes the data member bool DomResourceIcon::m_has_attr_resource
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon19m_has_attr_resource(
    DomResourceIcon *self,
    bool value) {
  self->m_has_attr_resource = value;
}

//  reads the data member uint DomResourceIcon::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_15DomResourceIcon10m_children(DomResourceIcon *self) {
  return self->m_children;
}

//  writes the data member uint DomResourceIcon::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon10m_children(
    DomResourceIcon *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member DomResourcePixmap * DomResourceIcon::m_normalOff
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_get_15DomResourceIcon11m_normalOff(
    DomResourceIcon *self) {
  return self->m_normalOff;
}

//  writes the data member DomResourcePixmap * DomResourceIcon::m_normalOff
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon11m_normalOff(
    DomResourceIcon *self,
    DomResourcePixmap *value) {
  self->m_normalOff = value;
}

//  reads the data member DomResourcePixmap * DomResourceIcon::m_normalOn
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_get_15DomResourceIcon10m_normalOn(
    DomResourceIcon *self) {
  return self->m_normalOn;
}

//  writes the data member DomResourcePixmap * DomResourceIcon::m_normalOn
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon10m_normalOn(
    DomResourceIcon *self,
    DomResourcePixmap *value) {
  self->m_normalOn = value;
}

//  reads the data member DomResourcePixmap * DomResourceIcon::m_disabledOff
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_get_15DomResourceIcon13m_disabledOff(
    DomResourceIcon *self) {
  return self->m_disabledOff;
}

//  writes the data member DomResourcePixmap * DomResourceIcon::m_disabledOff
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon13m_disabledOff(
    DomResourceIcon *self,
    DomResourcePixmap *value) {
  self->m_disabledOff = value;
}

//  reads the data member DomResourcePixmap * DomResourceIcon::m_disabledOn
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_get_15DomResourceIcon12m_disabledOn(
    DomResourceIcon *self) {
  return self->m_disabledOn;
}

//  writes the data member DomResourcePixmap * DomResourceIcon::m_disabledOn
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon12m_disabledOn(
    DomResourceIcon *self,
    DomResourcePixmap *value) {
  self->m_disabledOn = value;
}

//  reads the data member DomResourcePixmap * DomResourceIcon::m_activeOff
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_get_15DomResourceIcon11m_activeOff(
    DomResourceIcon *self) {
  return self->m_activeOff;
}

//  writes the data member DomResourcePixmap * DomResourceIcon::m_activeOff
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon11m_activeOff(
    DomResourceIcon *self,
    DomResourcePixmap *value) {
  self->m_activeOff = value;
}

//  reads the data member DomResourcePixmap * DomResourceIcon::m_activeOn
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_get_15DomResourceIcon10m_activeOn(
    DomResourceIcon *self) {
  return self->m_activeOn;
}

//  writes the data member DomResourcePixmap * DomResourceIcon::m_activeOn
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon10m_activeOn(
    DomResourceIcon *self,
    DomResourcePixmap *value) {
  self->m_activeOn = value;
}

//  reads the data member DomResourcePixmap * DomResourceIcon::m_selectedOff
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_get_15DomResourceIcon13m_selectedOff(
    DomResourceIcon *self) {
  return self->m_selectedOff;
}

//  writes the data member DomResourcePixmap * DomResourceIcon::m_selectedOff
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon13m_selectedOff(
    DomResourceIcon *self,
    DomResourcePixmap *value) {
  self->m_selectedOff = value;
}

//  reads the data member DomResourcePixmap * DomResourceIcon::m_selectedOn
extern "C" Q_DECL_EXPORT
DomResourcePixmap *ritual_get_15DomResourceIcon12m_selectedOn(
    DomResourceIcon *self) {
  return self->m_selectedOn;
}

//  writes the data member DomResourcePixmap * DomResourceIcon::m_selectedOn
extern "C" Q_DECL_EXPORT
void ritual_set_15DomResourceIcon12m_selectedOn(
    DomResourceIcon *self,
    DomResourcePixmap *value) {
  self->m_selectedOn = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomResourceIcon, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomResourceIcon() {
  return new QMetaType(QMetaType::fromType<DomResourceIcon>());
}
