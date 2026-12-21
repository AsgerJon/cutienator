//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomResources, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomResources::DomResources()
extern "C" Q_DECL_EXPORT
DomResources *ritual_cute_dom_resources_new() {
  return new DomResources();
}

//  DomResources::~DomResources()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resources_delete(DomResources *self) {
  delete self;
}

//  void DomResources::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resources_read(
    DomResources *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomResources::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resources_write(
    const DomResources *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomResources::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_resources_hasAttributeName(const DomResources *self) {
  return self->hasAttributeName();
}

//  QString DomResources::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_resources_attributeName(const DomResources *self) {
  return new QString(self->attributeName());
}

//  void DomResources::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resources_setAttributeName(
    DomResources *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomResources::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resources_clearAttributeName(DomResources *self) {
  self->clearAttributeName();
}

//  QList<DomResource *> DomResources::elementInclude() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_resources_elementInclude_count(
    const DomResources *self) {
  return int(self->elementInclude().size());
}

//  QList<DomResource *> DomResources::elementInclude() const: one of them
extern "C" Q_DECL_EXPORT
DomResource *ritual_cute_dom_resources_elementInclude_at(
    const DomResources *self,
    int place) {
  const QList<DomResource *> list = self->elementInclude();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomResources::setElementInclude(const QList<DomResource *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_resources_setElementInclude(
    DomResources *self,
    DomResource *const *items,
    int count) {
  QList<DomResource *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementInclude(list);
}
