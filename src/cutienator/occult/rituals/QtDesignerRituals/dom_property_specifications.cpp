//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomPropertySpecifications, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomPropertySpecifications::DomPropertySpecifications()
extern "C" Q_DECL_EXPORT
DomPropertySpecifications *ritual_cute_dom_property_specifications_new() {
  return new DomPropertySpecifications();
}

//  DomPropertySpecifications::~DomPropertySpecifications()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_specifications_delete(
    DomPropertySpecifications *self) {
  delete self;
}

//  void DomPropertySpecifications::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_specifications_read(
    DomPropertySpecifications *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomPropertySpecifications::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_specifications_write(
    const DomPropertySpecifications *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomPropertyToolTip *> DomPropertySpecifications::elementTooltip() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_property_specifications_elementTooltip_count(
    const DomPropertySpecifications *self) {
  return int(self->elementTooltip().size());
}

//  QList<DomPropertyToolTip *> DomPropertySpecifications::elementTooltip() const: one of them
extern "C" Q_DECL_EXPORT
DomPropertyToolTip *ritual_cute_dom_property_specifications_elementTooltip_at(
    const DomPropertySpecifications *self,
    int place) {
  const QList<DomPropertyToolTip *> list = self->elementTooltip();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomPropertySpecifications::setElementTooltip(const QList<DomPropertyToolTip *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_specifications_setElementTooltip(
    DomPropertySpecifications *self,
    DomPropertyToolTip *const *items,
    int count) {
  QList<DomPropertyToolTip *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementTooltip(list);
}

//  QList<DomStringPropertySpecification *> DomPropertySpecifications::elementStringpropertyspecification() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_property_specifications_elementStringpropertyspecification_count(
    const DomPropertySpecifications *self) {
  return int(self->elementStringpropertyspecification().size());
}

//  QList<DomStringPropertySpecification *> DomPropertySpecifications::elementStringpropertyspecification() const: one of them
extern "C" Q_DECL_EXPORT
DomStringPropertySpecification *ritual_cute_dom_property_specifications_elementStringpropertyspecification_at(
    const DomPropertySpecifications *self,
    int place) {
  const QList<DomStringPropertySpecification *> list = self->elementStringpropertyspecification();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomPropertySpecifications::setElementStringpropertyspecification(const QList<DomStringPropertySpecification *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_specifications_setElementStringpropertyspecification(
    DomPropertySpecifications *self,
    DomStringPropertySpecification *const *items,
    int count) {
  QList<DomStringPropertySpecification *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementStringpropertyspecification(list);
}
