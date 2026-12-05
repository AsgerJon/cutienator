//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/6.12.0/QtDataVisualization/private/thememanager_p.h,
//  Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'ThemeManager' is pasted
//  in, cut from what the moc of Qt 6.12.0 writes for its header: Qt's
//  library keeps it to itself; added are 5 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/thememanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtDataVisualization/q3dtheme.h>
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <QtGui/qfont.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtDataVisualization/private/thememanager_p.h>
#include <QtDataVisualization/private/q3dtheme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//    NOASSERTION
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 10, as local:thememanager.cpp:defaultColorLevel
const float defaultColorLevel = 0.5f;

//  from QtDataVisualization__ThemeManager.cpp, line 1, as moc:ThemeManager
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN12ThemeManagerE_t {};
} // unnamed namespace

template <> constexpr inline auto ThemeManager::qt_create_metaobjectdata<qt_meta_tag_ZN12ThemeManagerE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "ThemeManager"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<ThemeManager, qt_meta_tag_ZN12ThemeManagerE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject ThemeManager::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN12ThemeManagerE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN12ThemeManagerE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN12ThemeManagerE_t>.metaTypes,
    nullptr
} };

void ThemeManager::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<ThemeManager *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *ThemeManager::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *ThemeManager::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN12ThemeManagerE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int ThemeManager::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 12, as _ZN12ThemeManagerC1EP20Abstract3DController
inline ThemeManager::ThemeManager(Abstract3DController *controller)
    : m_activeTheme(0),
      m_controller(controller)
{
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 18, as _ZN12ThemeManagerD1Ev
inline ThemeManager::~ThemeManager()
{
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 22, as _ZN12ThemeManager8addThemeEP8Q3DTheme
inline void ThemeManager::addTheme(Q3DTheme *theme)
{
    Q_ASSERT(theme);
    ThemeManager *owner = qobject_cast<ThemeManager *>(theme->parent());
    if (owner != this) {
        Q_ASSERT_X(!owner, "addTheme", "Theme already attached to a graph.");
        theme->setParent(this);
    }
    if (!m_themes.contains(theme))
        m_themes.append(theme);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 34, as _ZN12ThemeManager12releaseThemeEP8Q3DTheme
inline void ThemeManager::releaseTheme(Q3DTheme *theme)
{
    if (theme && m_themes.contains(theme)) {
        // Clear the default status from released default theme
        if (theme->d_ptr->isDefaultTheme())
            theme->d_ptr->setDefaultTheme(false);

        // If the theme is in use, replace it with a temporary one
        if (theme == m_activeTheme)
            setActiveTheme(0);

        m_themes.removeAll(theme);
        theme->setParent(0);
    }
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 50, as _ZN12ThemeManager14setActiveThemeEP8Q3DTheme
inline void ThemeManager::setActiveTheme(Q3DTheme *theme)
{
    // Setting null theme indicates using default theme
    if (!theme) {
        theme = new Q3DTheme;
        theme->d_ptr->setDefaultTheme(true);
    }

    // If the old theme is default theme, delete it
    Q3DTheme *oldTheme = m_activeTheme;
    if (oldTheme) {
        if (oldTheme->d_ptr->isDefaultTheme()) {
            m_themes.removeAll(oldTheme);
            delete oldTheme;
            oldTheme = 0;
        } else {
            // Disconnect the old theme from use
            disconnect(m_activeTheme->d_ptr.data(), 0, m_controller, 0);
            disconnect(m_activeTheme, 0, m_controller, 0);
        }
    }

    // Assume ownership
    addTheme(theme);

    m_activeTheme = theme;

    // Reset all bits to dirty for sync
    if (theme->d_ptr->isForcePredefinedType())
        m_activeTheme->d_ptr->resetDirtyBits();

    // Connect signals from new one
    connectThemeSignals();
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 85, as _ZNK12ThemeManager11activeThemeEv
inline Q3DTheme *ThemeManager::activeTheme() const
{
    return m_activeTheme;
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 90, as _ZNK12ThemeManager6themesEv
inline QList<Q3DTheme *> ThemeManager::themes() const
{
    return m_themes;
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 95, as _ZN12ThemeManager19connectThemeSignalsEv
inline void ThemeManager::connectThemeSignals()
{
    connect(m_activeTheme, &Q3DTheme::colorStyleChanged,
            m_controller, &Abstract3DController::handleThemeColorStyleChanged);
    connect(m_activeTheme, &Q3DTheme::baseColorsChanged,
            m_controller, &Abstract3DController::handleThemeBaseColorsChanged);
    connect(m_activeTheme, &Q3DTheme::singleHighlightColorChanged,
            m_controller, &Abstract3DController::handleThemeSingleHighlightColorChanged);
    connect(m_activeTheme, &Q3DTheme::multiHighlightColorChanged,
            m_controller, &Abstract3DController::handleThemeMultiHighlightColorChanged);
    connect(m_activeTheme, &Q3DTheme::baseGradientsChanged,
            m_controller, &Abstract3DController::handleThemeBaseGradientsChanged);
    connect(m_activeTheme, &Q3DTheme::singleHighlightGradientChanged,
            m_controller, &Abstract3DController::handleThemeSingleHighlightGradientChanged);
    connect(m_activeTheme, &Q3DTheme::multiHighlightGradientChanged,
            m_controller, &Abstract3DController::handleThemeMultiHighlightGradientChanged);
    connect(m_activeTheme, &Q3DTheme::typeChanged,
            m_controller, &Abstract3DController::handleThemeTypeChanged);

    connect(m_activeTheme->d_ptr.data(), &Q3DThemePrivate::needRender,
            m_controller, &Abstract3DController::needRender);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 439, as _ZN12ThemeManager14createGradientERK6QColorf
inline QLinearGradient ThemeManager::createGradient(const QColor &color, float colorLevel)
{
    QColor startColor;
    QLinearGradient gradient = QLinearGradient(qreal(gradientTextureWidth),
                                               qreal(gradientTextureHeight),
                                               0.0, 0.0);;
    startColor.setRed(color.red() * colorLevel);
    startColor.setGreen(color.green() * colorLevel);
    startColor.setBlue(color.blue() * colorLevel);
    gradient.setColorAt(0.0, startColor);
    gradient.setColorAt(1.0, color);
    return gradient;
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 453, as _ZN12ThemeManager13setBaseColorsEP8Q3DThemeRK5QListI6QColorE
inline void ThemeManager::setBaseColors(Q3DTheme *theme, const QList<QColor> &colors)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.baseColorDirty)
        theme->setBaseColors(colors);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 459, as _ZN12ThemeManager18setBackgroundColorEP8Q3DThemeRK6QColor
inline void ThemeManager::setBackgroundColor(Q3DTheme *theme, const QColor &color)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.backgroundColorDirty)
        theme->setBackgroundColor(color);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 465, as _ZN12ThemeManager14setWindowColorEP8Q3DThemeRK6QColor
inline void ThemeManager::setWindowColor(Q3DTheme *theme, const QColor &color)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.windowColorDirty)
        theme->setWindowColor(color);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 471, as _ZN12ThemeManager12setTextColorEP8Q3DThemeRK6QColor
inline void ThemeManager::setTextColor(Q3DTheme *theme, const QColor &color)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.labelTextColorDirty)
        theme->setLabelTextColor(color);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 477, as _ZN12ThemeManager22setTextBackgroundColorEP8Q3DThemeRK6QColor
inline void ThemeManager::setTextBackgroundColor(Q3DTheme *theme, const QColor &color)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.labelBackgroundColorDirty)
        theme->setLabelBackgroundColor(color);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 483, as _ZN12ThemeManager16setGridLineColorEP8Q3DThemeRK6QColor
inline void ThemeManager::setGridLineColor(Q3DTheme *theme, const QColor &color)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.gridLineColorDirty)
        theme->setGridLineColor(color);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 489, as _ZN12ThemeManager23setSingleHighlightColorEP8Q3DThemeRK6QColor
inline void ThemeManager::setSingleHighlightColor(Q3DTheme *theme, const QColor &color)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.singleHighlightColorDirty)
        theme->setSingleHighlightColor(color);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 495, as _ZN12ThemeManager22setMultiHighlightColorEP8Q3DThemeRK6QColor
inline void ThemeManager::setMultiHighlightColor(Q3DTheme *theme, const QColor &color)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.multiHighlightColorDirty)
        theme->setMultiHighlightColor(color);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 501, as _ZN12ThemeManager13setLightColorEP8Q3DThemeRK6QColor
inline void ThemeManager::setLightColor(Q3DTheme *theme, const QColor &color)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.lightColorDirty)
        theme->setLightColor(color);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 507, as _ZN12ThemeManager16setBaseGradientsEP8Q3DThemeRK5QListI15QLinearGradientE
inline void ThemeManager::setBaseGradients(Q3DTheme *theme, const QList<QLinearGradient> &gradients)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.baseGradientDirty)
        theme->setBaseGradients(gradients);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 513, as _ZN12ThemeManager26setSingleHighlightGradientEP8Q3DThemeRK15QLinearGradient
inline void ThemeManager::setSingleHighlightGradient(Q3DTheme *theme, const QLinearGradient &gradient)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.singleHighlightGradientDirty)
        theme->setSingleHighlightGradient(gradient);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 519, as _ZN12ThemeManager25setMultiHighlightGradientEP8Q3DThemeRK15QLinearGradient
inline void ThemeManager::setMultiHighlightGradient(Q3DTheme *theme, const QLinearGradient &gradient)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.multiHighlightGradientDirty)
        theme->setMultiHighlightGradient(gradient);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 525, as _ZN12ThemeManager16setLightStrengthEP8Q3DThemef
inline void ThemeManager::setLightStrength(Q3DTheme *theme, float strength)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.lightStrengthDirty)
        theme->setLightStrength(strength);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 531, as _ZN12ThemeManager23setAmbientLightStrengthEP8Q3DThemef
inline void ThemeManager::setAmbientLightStrength(Q3DTheme *theme, float strength)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.ambientLightStrengthDirty)
        theme->setAmbientLightStrength(strength);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 537, as _ZN12ThemeManager25setHighlightLightStrengthEP8Q3DThemef
inline void ThemeManager::setHighlightLightStrength(Q3DTheme *theme, float strength)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.highlightLightStrengthDirty)
        theme->setHighlightLightStrength(strength);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 543, as _ZN12ThemeManager21setLabelBorderEnabledEP8Q3DThemeb
inline void ThemeManager::setLabelBorderEnabled(Q3DTheme *theme, bool enabled)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.labelBorderEnabledDirty)
        theme->setLabelBorderEnabled(enabled);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 549, as _ZN12ThemeManager7setFontEP8Q3DThemeRK5QFont
inline void ThemeManager::setFont(Q3DTheme *theme, const QFont &font)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.fontDirty)
        theme->setFont(font);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 555, as _ZN12ThemeManager20setBackgroundEnabledEP8Q3DThemeb
inline void ThemeManager::setBackgroundEnabled(Q3DTheme *theme, bool enabled)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.backgroundEnabledDirty)
        theme->setBackgroundEnabled(enabled);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 561, as _ZN12ThemeManager14setGridEnabledEP8Q3DThemeb
inline void ThemeManager::setGridEnabled(Q3DTheme *theme, bool enabled)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.gridEnabledDirty)
        theme->setGridEnabled(enabled);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 567, as _ZN12ThemeManager25setLabelBackgroundEnabledEP8Q3DThemeb
inline void ThemeManager::setLabelBackgroundEnabled(Q3DTheme *theme, bool enabled)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.labelBackgroundEnabledDirty)
        theme->setLabelBackgroundEnabled(enabled);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 573, as _ZN12ThemeManager13setColorStyleEP8Q3DThemeNS0_10ColorStyleE
inline void ThemeManager::setColorStyle(Q3DTheme *theme, Q3DTheme::ColorStyle style)
{
    if (theme->d_ptr->isForcePredefinedType() || !theme->d_ptr->m_dirtyBits.colorStyleDirty)
        theme->setColorStyle(style);
}

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 9, as local:thememanager.cpp:defaultBuiltInColorLevel
const float defaultBuiltInColorLevel = 0.7f;

//  from ../qtdatavis3d/src/datavisualization/theme/thememanager.cpp, line 118, as _ZN12ThemeManager30setPredefinedPropertiesToThemeEP8Q3DThemeNS0_5ThemeE
inline void ThemeManager::setPredefinedPropertiesToTheme(Q3DTheme *theme, Q3DTheme::Theme type)
{
    QList<QColor> baseColors;
    QList<QLinearGradient> baseGradients;
    switch (type) {
    case Q3DTheme::ThemeQt: {
        baseColors.append(QColor(QRgb(0x80c342)));
        baseColors.append(QColor(QRgb(0x469835)));
        baseColors.append(QColor(QRgb(0x006325)));
        baseColors.append(QColor(QRgb(0x5caa15)));
        baseColors.append(QColor(QRgb(0x328930)));

        baseGradients.append(createGradient(baseColors.at(0), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(1), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(2), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(3), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(4), defaultColorLevel));

        setBackgroundEnabled(theme, true);
        setGridEnabled(theme, true);
        setFont(theme, QFont(QStringLiteral("Arial")));
        setLabelBackgroundEnabled(theme, true);
        setLightColor(theme, Qt::white);
        setBaseColors(theme, baseColors);
        setBackgroundColor(theme, QColor(QRgb(0xffffff)));
        setWindowColor(theme, QColor(QRgb(0xffffff)));
        setTextColor(theme, QColor(QRgb(0x35322f)));
        setTextBackgroundColor(theme, QColor(0xff, 0xff, 0xff, 0x99));
        setGridLineColor(theme, QColor(QRgb(0xd7d6d5)));
        setSingleHighlightColor(theme, QColor(QRgb(0x14aaff)));
        setMultiHighlightColor(theme, QColor(QRgb(0x6400aa)));
        setLightStrength(theme, 5.0f);
        setAmbientLightStrength(theme, 0.5f);
        setHighlightLightStrength(theme, 5.0f);
        setLabelBorderEnabled(theme, true);
        setColorStyle(theme, Q3DTheme::ColorStyleUniform);
        setBaseGradients(theme, baseGradients);
        setSingleHighlightGradient(theme, createGradient(QColor(QRgb(0x14aaff)),
                                                         defaultColorLevel));
        setMultiHighlightGradient(theme, createGradient(QColor(QRgb(0x6400aa)),
                                                        defaultColorLevel));
        break;
    }

    case Q3DTheme::ThemePrimaryColors: {
        baseColors.append(QColor(QRgb(0xffe400)));
        baseColors.append(QColor(QRgb(0xfaa106)));
        baseColors.append(QColor(QRgb(0xf45f0d)));
        baseColors.append(QColor(QRgb(0xfcba04)));
        baseColors.append(QColor(QRgb(0xf7800a)));

        baseGradients.append(createGradient(baseColors.at(0), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(1), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(2), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(3), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(4), defaultColorLevel));

        setBackgroundEnabled(theme, true);
        setGridEnabled(theme, true);
        setFont(theme, QFont(QStringLiteral("Arial")));
        setLabelBackgroundEnabled(theme, true);
        setLightColor(theme, Qt::white);
        setBaseColors(theme, baseColors);
        setBackgroundColor(theme, QColor(QRgb(0xffffff)));
        setWindowColor(theme, QColor(QRgb(0xffffff)));
        setTextColor(theme, QColor(QRgb(0x000000)));
        setTextBackgroundColor(theme, QColor(0xff, 0xff, 0xff, 0x99));
        setGridLineColor(theme, QColor(QRgb(0xd7d6d5)));
        setSingleHighlightColor(theme, QColor(QRgb(0x27beee)));
        setMultiHighlightColor(theme, QColor(QRgb(0xee1414)));
        setLightStrength(theme, 5.0f);
        setAmbientLightStrength(theme, 0.5f);
        setHighlightLightStrength(theme, 5.0f);
        setLabelBorderEnabled(theme, false);
        setColorStyle(theme, Q3DTheme::ColorStyleUniform);
        setBaseGradients(theme, baseGradients);
        setSingleHighlightGradient(theme, createGradient(QColor(QRgb(0x27beee)),
                                                         defaultColorLevel));
        setMultiHighlightGradient(theme, createGradient(QColor(QRgb(0xee1414)),
                                                        defaultColorLevel));
        break;
    }

    case Q3DTheme::ThemeDigia: {
        baseColors.append(QColor(QRgb(0xeaeaea)));
        baseColors.append(QColor(QRgb(0xa0a0a0)));
        baseColors.append(QColor(QRgb(0x626262)));
        baseColors.append(QColor(QRgb(0xbebebe)));
        baseColors.append(QColor(QRgb(0x818181)));

        baseGradients.append(createGradient(baseColors.at(0), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(1), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(2), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(3), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(4), defaultBuiltInColorLevel));

        setBackgroundEnabled(theme, true);
        setGridEnabled(theme, true);
        setFont(theme, QFont(QStringLiteral("Arial")));
        setLabelBackgroundEnabled(theme, true);
        setLightColor(theme, Qt::white);
        setBaseColors(theme, baseColors);
        setBackgroundColor(theme, QColor(QRgb(0xffffff)));
        setWindowColor(theme, QColor(QRgb(0xffffff)));
        setTextColor(theme, QColor(QRgb(0x000000)));
        setTextBackgroundColor(theme, QColor(0xff, 0xff, 0xff, 0x80));
        setGridLineColor(theme, QColor(QRgb(0xd7d6d5)));
        setSingleHighlightColor(theme, QColor(QRgb(0xfa0000)));
        setMultiHighlightColor(theme, QColor(QRgb(0x333333)));
        setLightStrength(theme, 5.0f);
        setAmbientLightStrength(theme, 0.5f);
        setHighlightLightStrength(theme, 5.0f);
        setLabelBorderEnabled(theme, false);
        setColorStyle(theme, Q3DTheme::ColorStyleObjectGradient);
        setBaseGradients(theme, baseGradients);
        setSingleHighlightGradient(theme, createGradient(QColor(QRgb(0xfa0000)),
                                                         defaultBuiltInColorLevel));
        setMultiHighlightGradient(theme, createGradient(QColor(QRgb(0x333333)),
                                                        defaultBuiltInColorLevel));
        break;
    }

    case Q3DTheme::ThemeStoneMoss: {
        baseColors.append(QColor(QRgb(0xbeb32b)));
        baseColors.append(QColor(QRgb(0x928327)));
        baseColors.append(QColor(QRgb(0x665423)));
        baseColors.append(QColor(QRgb(0xa69929)));
        baseColors.append(QColor(QRgb(0x7c6c25)));

        baseGradients.append(createGradient(baseColors.at(0), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(1), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(2), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(3), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(4), defaultColorLevel));

        setBackgroundEnabled(theme, true);
        setGridEnabled(theme, true);
        setFont(theme, QFont(QStringLiteral("Arial")));
        setLabelBackgroundEnabled(theme, true);
        setLightColor(theme, Qt::white);
        setBaseColors(theme, baseColors);
        setBackgroundColor(theme, QColor(QRgb(0x4d4d4f)));
        setWindowColor(theme, QColor(QRgb(0x4d4d4f)));
        setTextColor(theme, QColor(QRgb(0xffffff)));
        setTextBackgroundColor(theme, QColor(0x4d, 0x4d, 0x4f, 0xcd));
        setGridLineColor(theme, QColor(QRgb(0x3e3e40)));
        setSingleHighlightColor(theme, QColor(QRgb(0xfbf6d6)));
        setMultiHighlightColor(theme, QColor(QRgb(0x442f20)));
        setLightStrength(theme, 5.0f);
        setAmbientLightStrength(theme, 0.5f);
        setHighlightLightStrength(theme, 5.0f);
        setLabelBorderEnabled(theme, true);
        setColorStyle(theme, Q3DTheme::ColorStyleUniform);
        setBaseGradients(theme, baseGradients);
        setSingleHighlightGradient(theme, createGradient(QColor(QRgb(0xfbf6d6)),
                                                         defaultColorLevel));
        setMultiHighlightGradient(theme, createGradient(QColor(QRgb(0x442f20)),
                                                        defaultColorLevel));
        break;
    }

    case Q3DTheme::ThemeArmyBlue: {
        baseColors.append(QColor(QRgb(0x495f76)));
        baseColors.append(QColor(QRgb(0x81909f)));
        baseColors.append(QColor(QRgb(0xbec5cd)));
        baseColors.append(QColor(QRgb(0x687a8d)));
        baseColors.append(QColor(QRgb(0xa3aeb9)));

        baseGradients.append(createGradient(baseColors.at(0), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(1), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(2), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(3), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(4), defaultBuiltInColorLevel));

        setBackgroundEnabled(theme, true);
        setGridEnabled(theme, true);
        setFont(theme, QFont(QStringLiteral("Arial")));
        setLabelBackgroundEnabled(theme, true);
        setLightColor(theme, Qt::white);
        setBaseColors(theme, baseColors);
        setBackgroundColor(theme, QColor(QRgb(0xd5d6d7)));
        setWindowColor(theme, QColor(QRgb(0xd5d6d7)));
        setTextColor(theme, QColor(QRgb(0x000000)));
        setTextBackgroundColor(theme, QColor(0xd5, 0xd6, 0xd7, 0xcd));
        setGridLineColor(theme, QColor(QRgb(0xaeadac)));
        setSingleHighlightColor(theme, QColor(QRgb(0x2aa2f9)));
        setMultiHighlightColor(theme, QColor(QRgb(0x103753)));
        setLightStrength(theme, 5.0f);
        setAmbientLightStrength(theme, 0.5f);
        setHighlightLightStrength(theme, 5.0f);
        setLabelBorderEnabled(theme, false);
        setColorStyle(theme, Q3DTheme::ColorStyleObjectGradient);
        setBaseGradients(theme, baseGradients);
        setSingleHighlightGradient(theme, createGradient(QColor(QRgb(0x2aa2f9)),
                                                         defaultBuiltInColorLevel));
        setMultiHighlightGradient(theme, createGradient(QColor(QRgb(0x103753)),
                                                        defaultBuiltInColorLevel));
        break;
    }

    case Q3DTheme::ThemeRetro: {
        baseColors.append(QColor(QRgb(0x533b23)));
        baseColors.append(QColor(QRgb(0x83715a)));
        baseColors.append(QColor(QRgb(0xb3a690)));
        baseColors.append(QColor(QRgb(0x6b563e)));
        baseColors.append(QColor(QRgb(0x9b8b75)));

        baseGradients.append(createGradient(baseColors.at(0), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(1), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(2), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(3), defaultBuiltInColorLevel));
        baseGradients.append(createGradient(baseColors.at(4), defaultBuiltInColorLevel));

        setBackgroundEnabled(theme, true);
        setGridEnabled(theme, true);
        setFont(theme, QFont(QStringLiteral("Arial")));
        setLabelBackgroundEnabled(theme, true);
        setLightColor(theme, Qt::white);
        setBaseColors(theme, baseColors);
        setBackgroundColor(theme, QColor(QRgb(0xe9e2ce)));
        setWindowColor(theme, QColor(QRgb(0xe9e2ce)));
        setTextColor(theme, QColor(QRgb(0x000000)));
        setTextBackgroundColor(theme, QColor(0xe9, 0xe2, 0xce, 0xc0));
        setGridLineColor(theme, QColor(QRgb(0xd0c0b0)));
        setSingleHighlightColor(theme, QColor(QRgb(0x8ea317)));
        setMultiHighlightColor(theme, QColor(QRgb(0xc25708)));
        setLightStrength(theme, 5.0f);
        setAmbientLightStrength(theme, 0.5f);
        setHighlightLightStrength(theme, 5.0f);
        setLabelBorderEnabled(theme, false);
        setColorStyle(theme, Q3DTheme::ColorStyleObjectGradient);
        setBaseGradients(theme, baseGradients);
        setSingleHighlightGradient(theme, createGradient(QColor(QRgb(0x8ea317)),
                                                         defaultBuiltInColorLevel));
        setMultiHighlightGradient(theme, createGradient(QColor(QRgb(0xc25708)),
                                                        defaultBuiltInColorLevel));
        break;
    }

    case Q3DTheme::ThemeEbony: {
        baseColors.append(QColor(QRgb(0xffffff)));
        baseColors.append(QColor(QRgb(0x999999)));
        baseColors.append(QColor(QRgb(0x474747)));
        baseColors.append(QColor(QRgb(0xc7c7c7)));
        baseColors.append(QColor(QRgb(0x6b6b6b)));

        baseGradients.append(createGradient(baseColors.at(0), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(1), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(2), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(3), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(4), defaultColorLevel));

        setBackgroundEnabled(theme, true);
        setGridEnabled(theme, true);
        setFont(theme, QFont(QStringLiteral("Arial")));
        setLabelBackgroundEnabled(theme, true);
        setLightColor(theme, Qt::white);
        setBaseColors(theme, baseColors);
        setBackgroundColor(theme, QColor(QRgb(0x000000)));
        setWindowColor(theme, QColor(QRgb(0x000000)));
        setTextColor(theme, QColor(QRgb(0xaeadac)));
        setTextBackgroundColor(theme, QColor(0x00, 0x00, 0x00, 0xcd));
        setGridLineColor(theme, QColor(QRgb(0x35322f)));
        setSingleHighlightColor(theme, QColor(QRgb(0xf5dc0d)));
        setMultiHighlightColor(theme, QColor(QRgb(0xd72222)));
        setLightStrength(theme, 5.0f);
        setAmbientLightStrength(theme, 0.5f);
        setHighlightLightStrength(theme, 5.0f);
        setLabelBorderEnabled(theme, false);
        setColorStyle(theme, Q3DTheme::ColorStyleUniform);
        setBaseGradients(theme, baseGradients);
        setSingleHighlightGradient(theme, createGradient(QColor(QRgb(0xf5dc0d)),
                                                         defaultColorLevel));
        setMultiHighlightGradient(theme, createGradient(QColor(QRgb(0xd72222)),
                                                        defaultColorLevel));
        break;
    }

    case Q3DTheme::ThemeIsabelle: {
        baseColors.append(QColor(QRgb(0xf9d900)));
        baseColors.append(QColor(QRgb(0xf09603)));
        baseColors.append(QColor(QRgb(0xe85506)));
        baseColors.append(QColor(QRgb(0xf5b802)));
        baseColors.append(QColor(QRgb(0xec7605)));

        baseGradients.append(createGradient(baseColors.at(0), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(1), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(2), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(3), defaultColorLevel));
        baseGradients.append(createGradient(baseColors.at(4), defaultColorLevel));

        setBackgroundEnabled(theme, true);
        setGridEnabled(theme, true);
        setFont(theme, QFont(QStringLiteral("Arial")));
        setLabelBackgroundEnabled(theme, true);
        setLightColor(theme, Qt::white);
        setBaseColors(theme, baseColors);
        setBackgroundColor(theme, QColor(QRgb(0x000000)));
        setWindowColor(theme, QColor(QRgb(0x000000)));
        setTextColor(theme, QColor(QRgb(0xaeadac)));
        setTextBackgroundColor(theme, QColor(0x00, 0x00, 0x00, 0xc0));
        setGridLineColor(theme, QColor(QRgb(0x35322f)));
        setSingleHighlightColor(theme, QColor(QRgb(0xfff7cc)));
        setMultiHighlightColor(theme, QColor(QRgb(0xde0a0a)));
        setLightStrength(theme, 5.0f);
        setAmbientLightStrength(theme, 0.5f);
        setHighlightLightStrength(theme, 5.0f);
        setLabelBorderEnabled(theme, false);
        setColorStyle(theme, Q3DTheme::ColorStyleUniform);
        setBaseGradients(theme, baseGradients);
        setSingleHighlightGradient(theme, createGradient(QColor(QRgb(0xfff7cc)),
                                                         defaultColorLevel));
        setMultiHighlightGradient(theme, createGradient(QColor(QRgb(0xde0a0a)),
                                                        defaultColorLevel));
        break;
    }
    default:
        break;
    }
}
//  -----------------------------------------------------------------------

//  A ThemeManager that Python can take functions over in. Every ThemeManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteThemeManagerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteThemeManagerCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteThemeManagerCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteThemeManagerCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteThemeManagerCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteThemeManagerCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteThemeManagerCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteThemeManager : public ThemeManager {
public:
  using ThemeManager::ThemeManager;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteThemeManagerCall0 call = reinterpret_cast<CuteThemeManagerCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteThemeManagerCall1 call = reinterpret_cast<CuteThemeManagerCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteThemeManagerCall2 call = reinterpret_cast<CuteThemeManagerCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteThemeManagerCall3 call = reinterpret_cast<CuteThemeManagerCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteThemeManagerCall4 call = reinterpret_cast<CuteThemeManagerCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteThemeManagerCall5 call = reinterpret_cast<CuteThemeManagerCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteThemeManagerCall6 call = reinterpret_cast<CuteThemeManagerCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : ThemeManager::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return ThemeManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *ThemeManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12ThemeManager10metaObjectEv(
    const ThemeManager *self) {
  return self->metaObject();
}

//  void *ThemeManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12ThemeManager11qt_metacastEPKc(
    ThemeManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int ThemeManager::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12ThemeManager11qt_metacallEN11QMetaObject4CallEiPPv(
    ThemeManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString ThemeManager::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12ThemeManager2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(ThemeManager::tr(s, c, n));
}

//  ThemeManager::ThemeManager(Abstract3DController *controller)
extern "C" Q_DECL_EXPORT
ThemeManager *ritual_ZN12ThemeManagerC1EP20Abstract3DController(
    Abstract3DController *controller) {
  return new CuteThemeManager(controller);
}

//  ThemeManager::~ThemeManager()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManagerD1Ev(ThemeManager *self) {
  delete self;
}

//  void ThemeManager::addTheme(Q3DTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager8addThemeEP8Q3DTheme(
    ThemeManager *self,
    Q3DTheme *theme) {
  self->addTheme(theme);
}

//  void ThemeManager::releaseTheme(Q3DTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager12releaseThemeEP8Q3DTheme(
    ThemeManager *self,
    Q3DTheme *theme) {
  self->releaseTheme(theme);
}

//  void ThemeManager::setActiveTheme(Q3DTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager14setActiveThemeEP8Q3DTheme(
    ThemeManager *self,
    Q3DTheme *theme) {
  self->setActiveTheme(theme);
}

//  Q3DTheme *ThemeManager::activeTheme() const
extern "C" Q_DECL_EXPORT
Q3DTheme *ritual_ZNK12ThemeManager11activeThemeEv(const ThemeManager *self) {
  return self->activeTheme();
}

//  QList<Q3DTheme *> ThemeManager::themes() const
extern "C" Q_DECL_EXPORT
QList<Q3DTheme *> *ritual_ZNK12ThemeManager6themesEv(
    const ThemeManager *self) {
  return new QList<Q3DTheme *>(self->themes());
}

//  void ThemeManager::connectThemeSignals()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager19connectThemeSignalsEv(ThemeManager *self) {
  self->connectThemeSignals();
}

//  QLinearGradient ThemeManager::createGradient(const QColor &color, float
//      colorLevel)
extern "C" Q_DECL_EXPORT
QLinearGradient *ritual_ZN12ThemeManager14createGradientERK6QColorf(
    const QColor *color,
    float colorLevel) {
  return new QLinearGradient(
      ThemeManager::createGradient(
          *color,
          colorLevel));
}

//  void ThemeManager::setBaseColors(Q3DTheme *theme, const QList<QColor>
//      &colors)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager13setBaseColorsEP8Q3DThemeRK5QListI6QColorE(
    Q3DTheme *theme,
    const QList<QColor> *colors) {
  ThemeManager::setBaseColors(theme, *colors);
}

//  void ThemeManager::setBackgroundColor(Q3DTheme *theme, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager18setBackgroundColorEP8Q3DThemeRK6QColor(
    Q3DTheme *theme,
    const QColor *color) {
  ThemeManager::setBackgroundColor(theme, *color);
}

//  void ThemeManager::setWindowColor(Q3DTheme *theme, const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager14setWindowColorEP8Q3DThemeRK6QColor(
    Q3DTheme *theme,
    const QColor *color) {
  ThemeManager::setWindowColor(theme, *color);
}

//  void ThemeManager::setTextColor(Q3DTheme *theme, const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager12setTextColorEP8Q3DThemeRK6QColor(
    Q3DTheme *theme,
    const QColor *color) {
  ThemeManager::setTextColor(theme, *color);
}

//  void ThemeManager::setTextBackgroundColor(Q3DTheme *theme, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager22setTextBackgroundColorEP8Q3DThemeRK6QColor(
    Q3DTheme *theme,
    const QColor *color) {
  ThemeManager::setTextBackgroundColor(theme, *color);
}

//  void ThemeManager::setGridLineColor(Q3DTheme *theme, const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager16setGridLineColorEP8Q3DThemeRK6QColor(
    Q3DTheme *theme,
    const QColor *color) {
  ThemeManager::setGridLineColor(theme, *color);
}

//  void ThemeManager::setSingleHighlightColor(Q3DTheme *theme, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager23setSingleHighlightColorEP8Q3DThemeRK6QColor(
    Q3DTheme *theme,
    const QColor *color) {
  ThemeManager::setSingleHighlightColor(theme, *color);
}

//  void ThemeManager::setMultiHighlightColor(Q3DTheme *theme, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager22setMultiHighlightColorEP8Q3DThemeRK6QColor(
    Q3DTheme *theme,
    const QColor *color) {
  ThemeManager::setMultiHighlightColor(theme, *color);
}

//  void ThemeManager::setLightColor(Q3DTheme *theme, const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager13setLightColorEP8Q3DThemeRK6QColor(
    Q3DTheme *theme,
    const QColor *color) {
  ThemeManager::setLightColor(theme, *color);
}

//  void ThemeManager::setBaseGradients(Q3DTheme *theme, const
//      QList<QLinearGradient> &gradients)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager16setBaseGradientsEP8Q3DThemeRK5QListI15QLinearGradientE(
    Q3DTheme *theme,
    const QList<QLinearGradient> *gradients) {
  ThemeManager::setBaseGradients(theme, *gradients);
}

//  void ThemeManager::setSingleHighlightGradient(Q3DTheme *theme, const
//      QLinearGradient &gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager26setSingleHighlightGradientEP8Q3DThemeRK15QLinearGradient(
    Q3DTheme *theme,
    const QLinearGradient *gradient) {
  ThemeManager::setSingleHighlightGradient(theme, *gradient);
}

//  void ThemeManager::setMultiHighlightGradient(Q3DTheme *theme, const
//      QLinearGradient &gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager25setMultiHighlightGradientEP8Q3DThemeRK15QLinearGradient(
    Q3DTheme *theme,
    const QLinearGradient *gradient) {
  ThemeManager::setMultiHighlightGradient(theme, *gradient);
}

//  void ThemeManager::setLightStrength(Q3DTheme *theme, float strength)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager16setLightStrengthEP8Q3DThemef(
    Q3DTheme *theme,
    float strength) {
  ThemeManager::setLightStrength(theme, strength);
}

//  void ThemeManager::setAmbientLightStrength(Q3DTheme *theme, float
//      strength)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager23setAmbientLightStrengthEP8Q3DThemef(
    Q3DTheme *theme,
    float strength) {
  ThemeManager::setAmbientLightStrength(theme, strength);
}

//  void ThemeManager::setHighlightLightStrength(Q3DTheme *theme, float
//      strength)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager25setHighlightLightStrengthEP8Q3DThemef(
    Q3DTheme *theme,
    float strength) {
  ThemeManager::setHighlightLightStrength(theme, strength);
}

//  void ThemeManager::setLabelBorderEnabled(Q3DTheme *theme, bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager21setLabelBorderEnabledEP8Q3DThemeb(
    Q3DTheme *theme,
    bool enabled) {
  ThemeManager::setLabelBorderEnabled(theme, enabled);
}

//  void ThemeManager::setFont(Q3DTheme *theme, const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager7setFontEP8Q3DThemeRK5QFont(
    Q3DTheme *theme,
    const QFont *font) {
  ThemeManager::setFont(theme, *font);
}

//  void ThemeManager::setBackgroundEnabled(Q3DTheme *theme, bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager20setBackgroundEnabledEP8Q3DThemeb(
    Q3DTheme *theme,
    bool enabled) {
  ThemeManager::setBackgroundEnabled(theme, enabled);
}

//  void ThemeManager::setGridEnabled(Q3DTheme *theme, bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager14setGridEnabledEP8Q3DThemeb(
    Q3DTheme *theme,
    bool enabled) {
  ThemeManager::setGridEnabled(theme, enabled);
}

//  void ThemeManager::setLabelBackgroundEnabled(Q3DTheme *theme, bool
//      enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager25setLabelBackgroundEnabledEP8Q3DThemeb(
    Q3DTheme *theme,
    bool enabled) {
  ThemeManager::setLabelBackgroundEnabled(theme, enabled);
}

//  void ThemeManager::setColorStyle(Q3DTheme *theme, Q3DTheme::ColorStyle
//      style)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager13setColorStyleEP8Q3DThemeNS0_10ColorStyleE(
    Q3DTheme *theme,
    Q3DTheme::ColorStyle style) {
  ThemeManager::setColorStyle(theme, style);
}

//  a Python function taken by a CuteThemeManager, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_ThemeManager(
    ThemeManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteThemeManager *>(self)->take(key, call);
}

//  the method list moc wrote for ThemeManager, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_ThemeManager() {
  return &ThemeManager::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Q3DTheme * ThemeManager::m_activeTheme
extern "C" Q_DECL_EXPORT
Q3DTheme *ritual_get_12ThemeManager13m_activeTheme(ThemeManager *self) {
  return self->m_activeTheme;
}

//  writes the data member Q3DTheme * ThemeManager::m_activeTheme
extern "C" Q_DECL_EXPORT
void ritual_set_12ThemeManager13m_activeTheme(
    ThemeManager *self,
    Q3DTheme *value) {
  self->m_activeTheme = value;
}

//  reads the data member QList<Q3DTheme *> ThemeManager::m_themes
extern "C" Q_DECL_EXPORT
QList<Q3DTheme *> *ritual_get_12ThemeManager8m_themes(ThemeManager *self) {
  return &self->m_themes;
}

//  writes the data member QList<Q3DTheme *> ThemeManager::m_themes
extern "C" Q_DECL_EXPORT
void ritual_set_12ThemeManager8m_themes(
    ThemeManager *self,
    const QList<Q3DTheme *> *value) {
  self->m_themes = *value;
}

//  reads the data member Abstract3DController * ThemeManager::m_controller
extern "C" Q_DECL_EXPORT
Abstract3DController *ritual_get_12ThemeManager12m_controller(
    ThemeManager *self) {
  return self->m_controller;
}

//  writes the data member Abstract3DController * ThemeManager::m_controller
extern "C" Q_DECL_EXPORT
void ritual_set_12ThemeManager12m_controller(
    ThemeManager *self,
    Abstract3DController *value) {
  self->m_controller = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void ThemeManager::setPredefinedPropertiesToTheme(Q3DTheme *theme,
//      Q3DTheme::Theme type)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ThemeManager30setPredefinedPropertiesToThemeEP8Q3DThemeNS0_5ThemeE(
    Q3DTheme *theme,
    Q3DTheme::Theme type) {
  ThemeManager::setPredefinedPropertiesToTheme(theme, type);
}
