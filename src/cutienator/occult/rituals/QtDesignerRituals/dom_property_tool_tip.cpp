//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomPropertyToolTip, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomPropertyToolTip::DomPropertyToolTip()
extern "C" Q_DECL_EXPORT
DomPropertyToolTip *ritual_cute_dom_property_tool_tip_new() {
  return new DomPropertyToolTip();
}

//  DomPropertyToolTip::~DomPropertyToolTip()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_tool_tip_delete(DomPropertyToolTip *self) {
  delete self;
}

//  void DomPropertyToolTip::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_tool_tip_read(
    DomPropertyToolTip *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomPropertyToolTip::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_tool_tip_write(
    const DomPropertyToolTip *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomPropertyToolTip::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_property_tool_tip_hasAttributeName(
    const DomPropertyToolTip *self) {
  return self->hasAttributeName();
}

//  QString DomPropertyToolTip::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_property_tool_tip_attributeName(
    const DomPropertyToolTip *self) {
  return new QString(self->attributeName());
}

//  void DomPropertyToolTip::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_tool_tip_setAttributeName(
    DomPropertyToolTip *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomPropertyToolTip::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_tool_tip_clearAttributeName(
    DomPropertyToolTip *self) {
  self->clearAttributeName();
}
