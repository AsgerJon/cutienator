//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomIncludes, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomIncludes::DomIncludes()
extern "C" Q_DECL_EXPORT
DomIncludes *ritual_cute_dom_includes_new() {
  return new DomIncludes();
}

//  DomIncludes::~DomIncludes()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_includes_delete(DomIncludes *self) {
  delete self;
}

//  void DomIncludes::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_includes_read(
    DomIncludes *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomIncludes::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_includes_write(
    const DomIncludes *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomInclude *> DomIncludes::elementInclude() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_includes_elementInclude_count(const DomIncludes *self) {
  return int(self->elementInclude().size());
}

//  QList<DomInclude *> DomIncludes::elementInclude() const: one of them
extern "C" Q_DECL_EXPORT
DomInclude *ritual_cute_dom_includes_elementInclude_at(
    const DomIncludes *self,
    int place) {
  const QList<DomInclude *> list = self->elementInclude();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomIncludes::setElementInclude(const QList<DomInclude *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_includes_setElementInclude(
    DomIncludes *self,
    DomInclude *const *items,
    int count) {
  QList<DomInclude *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementInclude(list);
}
