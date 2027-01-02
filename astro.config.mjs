import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

const label = (en, zh) => ({ label: en, translations: { 'zh-CN': zh } });
const group = (en, zh, items, collapsed = false) => ({ ...label(en, zh), items, collapsed });
const event = (id) => 'reference/ecs-event-0x' + id;

export default defineConfig({
  site: 'https://shioumiusi.github.io',
  base: '/WRPL-Protocol',
  integrations: [
    starlight({
      title: 'WRPL Protocol',
      defaultLocale: 'en',
      locales: {
        en: { label: 'English' },
        'zh-cn': { label: '简体中文', lang: 'zh-CN' },
      },
      sidebar: [
        { slug: 'index', ...label('WRPL dictionary', 'WRPL 字典索引') },
        group('File and packet stream', '文件与包流', [
          'wire',
          'versions',
          'frames',
        ]),
        group('2 · FlightModel (FM)', '2 · 飞行模型（FM）', [
          'fm', 'fm/engines', 'fm/sensors', 'fm/byte-pairs', 'fm/designation',
          'fm/seeker', 'fm/second-group',
        ]),
        'frames/chat',
        group('4 · Dagor MPI', '4 · Dagor MPI', [
          'mpi/encoding', 'mpi/replay', 'mpi/triggers', 'mpi/catalog', 'mpi/consumers', 'mpi/arguments', 'mpi/members', 'mpi/cockpit', 'reference/mpi-index', 'framing', 'mpi',
          group('By function', '按功能查询', [
            'reference/mpi-combat', 'reference/mpi-damage', 'reference/mpi-unit',
            'reference/mpi-logistics', 'reference/mpi-mission', 'reference/mpi-replay',
          ], true),
          'reference/mpi-unknown', 'reference/mpi-0xf117',
        ], true),
        'frames/segment',
        group('6 · ECS', '6 · ECS', [
          'entities', 'ecs/classes', 'ecs/components', 'ecs/templates', 'ecs/component-matching',
          group('Damage & fire', '毁伤与火灾事件', [
            event('b99f9703'), event('c3125684'), event('589c510a'), event('cc8b46ca'),
          ], true),
          group('Ammunition events', '弹药事件', [
            event('68e53f5d'), event('0bb08a3b'), event('41d8dea8'),
          ], true),
          group('Naval events', '舰船事件', [event('93a6ec2c'), event('ba3383c0')], true),
        ], true),
        'frames/snapshot',
        group('Battlefield systems', '战场系统', [
          'weapons', 'systems/weapon-events', 'systems/radar', 'systems/damage', 'systems/ammo', 'systems/naval', 'systems/engines',
        ], true),
        group('Reconstruction', '战场重建', ['reconstruction/identity', 'reconstruction/trajectory', 'reconstruction/calculations', 'reconstruction/objects', 'reconstruction/ground'], true),
        group('Research & community', '研究与社区', ['research-fields', 'datamine', 'research', 'sources'], true),
      ],
    }),
  ],
});
